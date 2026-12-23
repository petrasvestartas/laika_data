import cadquery as cq
from types import SimpleNamespace as Measures
import math

def counterbore_hole(self, hole_dia, counterbore_dia, counterbore_depth, offset=None):
    if offset is None:
        offset = (0, 0)
    solid = self.findSolid()
    for face in self.objects:
        if isinstance(face, cq.Face):
            origin = face.Center()
            normal = face.normalAt()
            if abs(normal.dot(cq.Vector(0, 0, 1))) > 0.999:
                x_dir = cq.Vector(1, 0, 0)
            else:
                x_dir = cq.Vector(0, 0, 1).cross(normal)
            plane = cq.Plane(origin, x_dir, normal)
            plane.setOrigin2d(*offset)
            hole_center = plane.toWorldCoords((0, 0, 0))
            depth = self.largestDimension()
            cyl = cq.Solid.makeCylinder(0.5 * hole_dia, depth, hole_center, normal.multiply(-1))
            cb = cq.Solid.makeCylinder(0.5 * counterbore_dia, counterbore_depth, hole_center, normal.multiply(-1))
            solid = solid.cut(cyl).cut(cb)
    return self.newObject([solid])

cq.Workplane.counterbore_hole = counterbore_hole

class WallMountShelf:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        base = (
            cq.Workplane("XY")
            .rect(m.shelf_width, m.shelf_depth)
            .extrude(m.shelf_thickness)
        )
        back_wall = (
            cq.Workplane("XY")
            .rect(m.shelf_width, m.back_wall_height)
            .translate((0, m.shelf_depth/2 - m.back_wall_height/2, m.shelf_thickness/2))
            .extrude(m.back_wall_thickness)
        )
        body = base.union(back_wall)
        rib_solids = []
        for i in range(m.rib_count):
            rib = (
                cq.Workplane("XY")
                .workplane(offset=m.shelf_thickness)
                .translate(((i - (m.rib_count-1)/2) * m.rib_spacing, 0, 0))
                .rect(m.rib_width, m.shelf_depth)
                .extrude(m.rib_height)
            )
            rib_solids.append(rib)
        ribs = cq.Workplane("XY")
        for r in rib_solids:
            ribs = ribs.union(r)
        body = body.union(ribs)
        front_face = body.faces(">Y")
        edge_holes = (
            front_face.workplane()
            .pushPoints([
                (-m.shelf_width/2 + m.mount_edge_margin, 0),
                ( m.shelf_width/2 - m.mount_edge_margin, 0)
            ])
            .counterbore_hole(
                hole_dia=m.mount_hole_dia,
                counterbore_dia=m.mount_counterbore_dia,
                counterbore_depth=m.mount_counterbore_depth
            )
        )
        grid_points = []
        cols = m.mount_grid_cols
        spacing = m.mount_grid_spacing_x
        for i in range(cols):
            x = - (cols-1)/2 * spacing + i * spacing
            grid_points.append((x, 0))
        if grid_points:
            grid_holes = (
                front_face.workplane()
                .pushPoints(grid_points)
                .counterbore_hole(
                    hole_dia=m.mount_hole_dia,
                    counterbore_dia=m.mount_counterbore_dia,
                    counterbore_depth=m.mount_counterbore_depth
                )
            )
            body = body.union(edge_holes).union(grid_holes)
        else:
            body = body.union(edge_holes)
        self.model = body

measures = Measures(
    shelf_width=80.0,
    shelf_depth=30.0,
    shelf_thickness=5.0,
    back_wall_height=20.0,
    back_wall_thickness=3.0,
    rib_count=4,
    rib_spacing=15.0,
    rib_width=3.0,
    rib_height=4.0,
    mount_edge_margin=10.0,
    mount_hole_dia=4.0,
    mount_counterbore_dia=8.0,
    mount_counterbore_depth=2.0,
    mount_grid_cols=3,
    mount_grid_spacing_x=30.0,
)

result = WallMountShelf(cq.Workplane("XY"), measures).model