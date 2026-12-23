import cadquery as cq

bracket_length = 80.0
bracket_width = 40.0
bracket_thickness = 8.0
sensor_slot_length = 40.0
sensor_slot_width = 20.0
rib_height = 6.0
rib_thickness = 2.0
rib_spacing = 12.0
fillet_radius = 0.5
notch_depth = 10.0
notch_height = 5.0

half_length = bracket_length / 2.0
half_width = bracket_width / 2.0

base = (
    cq.Workplane("XY")
    .polyline([
        (-half_length, -half_width),
        (half_length, -half_width),
        (half_length, half_width - notch_height),
        (half_length - notch_depth, half_width),
        (-half_length, half_width),
    ])
    .close()
    .extrude(bracket_thickness)
)

base = (
    base.faces("<Z")
    .workplane()
    .center(0, 0)
    .rect(sensor_slot_length, sensor_slot_width)
    .cutBlind(-bracket_thickness)
)

rib_start = -half_length + 15.0
rib_end = half_length - 15.0
rib_positions = []
x = rib_start
while x <= rib_end:
    rib_positions.append((x, 0))
    x += rib_spacing

if rib_positions:
    base = (
        base.faces(">Z")
        .workplane()
        .pushPoints(rib_positions)
        .rect(rib_thickness, bracket_width - 10.0)
        .extrude(rib_height)
    )

base = base.edges("|Z").fillet(fillet_radius)

result = base.split(cq.Plane.XY)
