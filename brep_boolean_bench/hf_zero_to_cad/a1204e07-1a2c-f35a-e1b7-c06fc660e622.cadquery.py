import cadquery as cq

outer_radius = 45.0
wall_thickness = 2.0
inner_radius = outer_radius - wall_thickness
plate_depth = 20.0
plate_width = 2 * outer_radius
flange_thickness = 8.0
channel_depth = 30.0
hole_diameter = 5.0
hole_count = 7
chamfer_distance = 0.5
hole_spacing = (plate_width - 2 * wall_thickness) / (hole_count - 1)

base_plate = (
    cq.Workplane('XY')
    .rect(plate_width, plate_depth)
    .extrude(flange_thickness)
)

channel_void = (
    cq.Workplane('XZ')
    .moveTo(inner_radius, flange_thickness)
    .lineTo(inner_radius, flange_thickness + channel_depth)
    .lineTo(outer_radius, flange_thickness + channel_depth)
    .lineTo(outer_radius, flange_thickness)
    .close()
    .revolve(180)
)

result = (
    base_plate
    .cut(channel_void)
    .edges("|Z")
    .chamfer(chamfer_distance)
    .faces("<Z")
    .workplane()
    .rarray(hole_spacing, 0, hole_count, 1)
    .hole(hole_diameter)
)
