import cadquery as cq
import math

# Countersunk hole helper
def csk_face_hole(self, diameter, csk_diameter, csk_angle, depth=None, offset=None):
    ctx = self.findSolid()
    if depth is None:
        depth = self.largestDimension()
    if offset is None:
        offset = (0.0, 0.0)
    for face in self.objects:
        if isinstance(face, cq.Face):
            origin = face.Center()
            normal = face.normalAt()
            if normal.normalized() == cq.Vector(0, 0, 1):
                x_dir = cq.Vector(1, 0, 0)
            elif normal.normalized() == cq.Vector(0, 0, -1):
                x_dir = cq.Vector(-1, 0, 0)
            else:
                x_dir = cq.Vector(0, 0, 1).cross(normal)
            plane = cq.Plane(origin, x_dir, normal)
            plane.setOrigin2d(*offset)
            bore_dir = normal.multiply(-1)
            center = plane.toWorldCoords((0, 0, 0))
            hole = cq.Solid.makeCylinder(0.5 * diameter, depth, center, bore_dir)
            csk_r = 0.5 * csk_diameter
            csk_h = csk_r / math.tan(math.radians(0.5 * csk_angle))
            csk = cq.Solid.makeCone(csk_r, 0.0, csk_h, center, bore_dir)
            ctx = ctx.cut(hole.fuse(csk))
    return self.newObject([ctx])

cq.Workplane.csk_face_hole = csk_face_hole

# Dimensions (max 100 units)
tray_width = 80.0
tray_depth = 30.0
tray_thickness = 5.0
back_plate_extra = 4.0
channel_width = 70.0
channel_length = 20.0
channel_depth = 3.0
chamfer_len = 2.0
mount_hole_dia = 4.0
mount_head_dia = 8.0
mount_head_angle = 90.0

# Composite side profile (YZ plane) with back reinforcement
profile = (
    cq.Workplane('YZ')
    .polyline([
        (-tray_depth/2, 0),                     # inner bottom rear corner
        (-tray_depth/2, tray_thickness),        # inner top rear corner
        (-tray_depth/2 - back_plate_extra, tray_thickness),  # outer top back corner
        (-tray_depth/2 - back_plate_extra, 0),              # outer bottom back corner
    ])
    .close()
    .wire()
)

# Extrude profile across width to form the main body
body = profile.extrude(tray_width)

# Cut rectangular cable channel on top surface
channel = (
    body
    .faces('>Z')
    .workplane()
    .rect(channel_width, channel_length)
    .translate((0, (tray_depth/2 - channel_length/2), 0))
    .cutBlind(-channel_depth)
)

# Apply 45° chamfer on the front vertical edge of the channel
chamfered = (
    channel
    .edges('|Z and >Y')
    .chamfer(chamfer_len)
)

# Countersunk mounting hole on the outer back face
final = (
    chamfered
    .faces('<Y')
    .workplane()
    .csk_face_hole(
        diameter=mount_hole_dia,
        csk_diameter=mount_head_dia,
        csk_angle=mount_head_angle,
        offset=(0, 0)
    )
)

result = final