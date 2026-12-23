import cadquery as cq

outer_radius = 40.0
inner_radius = 22.0
height = 80.0
wall_thickness = outer_radius - inner_radius
pad_width = 50.0
pad_length = 30.0
pad_thickness = 5.0
mount_hole_diameter = 8.0
mount_hole_spacing = 30.0
chamfer_size = 2.0
inlet_diameter = 12.0
inlet_depth = 10.0
groove_diameter = 6.0
groove_radius = groove_diameter / 2.0
groove_turns = 4
groove_angle = 360.0 * groove_turns

groove_center_radius = inner_radius + wall_thickness / 2.0

block = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, height - 10)
    .lineTo(inner_radius, height - 10)
    .lineTo(inner_radius, 0)
    .close()
    .revolve()
)

top_pad = (
    block.faces(">Z")
    .workplane()
    .rect(pad_width, pad_length)
    .extrude(pad_thickness)
    .faces(">Z")
    .workplane()
    .pushPoints([
        (-mount_hole_spacing / 2.0, 0),
        (mount_hole_spacing / 2.0, 0)
    ])
    .hole(mount_hole_diameter)
    .edges("|Z")
    .chamfer(chamfer_size)
)

with_inlet = (
    top_pad.faces("<Z")
    .workplane()
    .circle(inlet_diameter / 2.0)
    .cutBlind(inlet_depth)
)

spiral_groove = (
    cq.Workplane("XZ")
    .center(groove_center_radius, 0)
    .circle(groove_radius)
    .twistExtrude(height, groove_angle, combine=False)
)

result = with_inlet.cut(spiral_groove)
