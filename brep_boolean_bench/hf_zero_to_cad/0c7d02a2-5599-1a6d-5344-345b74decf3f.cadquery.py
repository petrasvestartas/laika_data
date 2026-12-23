import cadquery as cq
import math

# Plugin for countersunk holes on faces
def csk_face_hole(self, diameter, csk_diameter, csk_angle, depth=None, offset=None):
    context_solid = self.findSolid()
    if depth is None:
        depth = self.largestDimension()
    if offset is None:
        offset = (0.0, 0.0)
    for face in self.objects:
        if isinstance(face, cq.Face):
            origin = face.Center()
            normal = face.normalAt()
            # Determine local X direction on the face
            if abs(normal.dot(cq.Vector(0, 0, 1)) - 1) < 1e-6:
                x_dir = cq.Vector(1, 0, 0)
            elif abs(normal.dot(cq.Vector(0, 0, -1)) - 1) < 1e-6:
                x_dir = cq.Vector(-1, 0, 0)
            else:
                x_dir = cq.Vector(0, 0, 1).cross(normal)
            plane = cq.Plane(origin, x_dir, normal)
            plane.setOrigin2d(*offset)
            bore_dir = normal.multiply(-1)
            center = plane.toWorldCoords((0, 0, 0))
            hole = cq.Solid.makeCylinder(0.5 * diameter, depth, center, bore_dir)
            csk_radius = 0.5 * csk_diameter
            csk_height = csk_radius / math.tan(math.radians(0.5 * csk_angle))
            csk = cq.Solid.makeCone(csk_radius, 0.0, csk_height, center, bore_dir)
            csk_hole = hole.fuse(csk)
            context_solid = context_solid.cut(csk_hole)
    return self.newObject([context_solid])

cq.Workplane.csk_face_hole = csk_face_hole

# Parameters
tri_base_width = 80.0
tri_base_height = 50.0
tri_thickness = 10.0
boss_radius = 10.0
boss_height = 20.0
chamfer_size = 1.0
countersink_diameter = 6.0
countersink_head_diameter = 12.0
countersink_angle = 82.0
hole_spacing = 30.0

# Triangular base sketch
tri_profile = (
    cq.Workplane("XY")
    .polyline([(-tri_base_width/2, 0), (tri_base_width/2, 0), (0, tri_base_height)])
    .close()
)
base = tri_profile.extrude(tri_thickness)

# Countersunk holes pattern on top face
half_spacing = hole_spacing/2
hole_offsets = [(-half_spacing, -half_spacing), (half_spacing, -half_spacing),
               (-half_spacing, half_spacing), (half_spacing, half_spacing)]
base_with_holes = base
for off in hole_offsets:
    base_with_holes = (
        base_with_holes
        .faces(">Z")
        .csk_face_hole(
            diameter=countersink_diameter,
            csk_diameter=countersink_head_diameter,
            csk_angle=countersink_angle,
            depth=tri_thickness + boss_height,
            offset=off
        )
    )

# Central boss
boss = (
    base_with_holes
    .faces(">Z")
    .workplane()
    .circle(boss_radius)
    .extrude(boss_height)
)

# Combine and chamfer outer edges
result = base_with_holes.union(boss)
result = result.edges("|Z").chamfer(chamfer_size)
