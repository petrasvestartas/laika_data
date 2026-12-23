import cadquery as cq

outer_radius = 40.0
wall_thickness = 5.0
inner_radius = outer_radius - wall_thickness
base_height = 10.0
slot_width = 4.0
slot_height = 20.0
slot_depth = wall_thickness + 2.0
num_slots = 12
slot_angle_increment = 360.0 / num_slots
slot_offset_z = base_height + 15.0
m3_diameter = 3.0
m3_depth = 12.0
chamfer_distance = 1.0
base_plate_size = 80.0
base_plate_thickness = 5.0
connection_height = 2.0
connection_radius = (inner_radius + outer_radius) / 2.0

profile = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, 0)
    .lineTo(inner_radius, base_height)
    .lineTo(outer_radius, base_height)
    .threePointArc((outer_radius, outer_radius), (0, outer_radius))
    .lineTo(inner_radius, 0)
    .close()
)
result = profile.revolve()

base_plate = (
    cq.Workplane("XY")
    .rect(base_plate_size, base_plate_size)
    .extrude(base_plate_thickness)
    .translate((0, 0, -base_plate_thickness))
)
hole_positions = [(-20, -20), (20, -20), (-20, 20), (20, 20)]
base_plate = base_plate.faces("<Z").workplane().pushPoints(hole_positions).circle(m3_diameter/2).cutBlind(-m3_depth)

connection = (
    cq.Workplane("XY")
    .circle(connection_radius)
    .extrude(connection_height * 2)
    .translate((0, 0, -connection_height))
)

for i in range(num_slots):
    angle = i * slot_angle_increment
    slot = (
        cq.Workplane("XZ")
        .moveTo(outer_radius, slot_offset_z)
        .rect(slot_width, slot_height)
        .extrude(slot_depth)
        .rotate((0, 0, 0), (0, 1, 0), angle)
    )
    result = result.cut(slot)

result = result.union(connection).union(base_plate)
result = result.edges("(>>Y or <<Y) and |Z").chamfer(chamfer_distance)
