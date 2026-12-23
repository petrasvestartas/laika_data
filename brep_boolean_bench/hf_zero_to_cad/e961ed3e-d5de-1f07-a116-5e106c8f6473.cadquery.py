import cadquery as cq

frame_leg_length = 40.0
frame_leg_width = 30.0
frame_thickness = 5.0
corner_height = 15.0
hole_diameter = 4.0
fillet_radius = 0.5
chamfer_distance = 0.8
rib_thickness = 2.0
rib_height = 3.0
rib_spacing = 6.0
mount_hole_diameter = 3.0
mount_hole_offset = 8.0

pts = [
    (0, 0),
    (frame_leg_length, 0),
    (frame_leg_length, frame_thickness),
    (frame_thickness, frame_thickness),
    (frame_thickness, frame_leg_width),
    (0, frame_leg_width),
]

result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(corner_height)
)

result = result.edges().chamfer(chamfer_distance)
result = result.edges().fillet(fillet_radius)

hole_center = frame_thickness / 2.0
result = (
    result.faces(">Z")
    .workplane()
    .center(hole_center, hole_center)
    .hole(hole_diameter)
)

rib_z_positions = [z for z in range(int(rib_spacing), int(corner_height - rib_spacing), int(rib_spacing))]
result = (
    result.faces(">X")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(0, z) for z in rib_z_positions])
    .rect(rib_thickness, rib_height)
    .cutBlind(-frame_thickness)
)
result = (
    result.faces(">Y")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(0, z) for z in rib_z_positions])
    .rect(rib_thickness, rib_height)
    .cutBlind(-frame_thickness)
)

outer_hole_positions = [
    (mount_hole_offset, mount_hole_offset),
    (frame_leg_length - mount_hole_offset, mount_hole_offset),
    (mount_hole_offset, frame_leg_width - mount_hole_offset),
    (frame_leg_length - mount_hole_offset, frame_leg_width - mount_hole_offset),
]
result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(outer_hole_positions)
    .hole(mount_hole_diameter)
)
