import cadquery as cq

inner_radius = 20
wall_thickness = 3
bellows_length = 60
chamfer_size = 0.5
vent_slot_length = 20
vent_slot_count = 8
pipe_extension = 5
flange_thickness = 5
rib_width = 2
rib_height = 12
rib_thickness = 2
rib_count = 12

cylinder = (
    cq.Workplane("XY")
    .circle(inner_radius + wall_thickness)
    .extrude(bellows_length)
)

bellows_shell = cylinder.shell(wall_thickness)

slot_depth = (inner_radius + wall_thickness + pipe_extension) * 2
slot = (
    cq.Workplane("XZ")
    .rect(wall_thickness + 0.2, vent_slot_length)
    .translate((inner_radius + wall_thickness / 2, 0, 0))
    .extrude(slot_depth)
)
combined_slots = slot
for i in range(1, vent_slot_count):
    angle = i * 360 / vent_slot_count
    combined_slots = combined_slots.union(slot.rotate((0, 0, 0), (0, 0, 1), angle))

bellows_with_slots = bellows_shell.cut(combined_slots)

rib = (
    cq.Workplane("XZ")
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
    .translate((inner_radius + wall_thickness + rib_width / 2, 0, 0))
)
combined_ribs = rib
for i in range(1, rib_count):
    angle = i * 360 / rib_count
    combined_ribs = combined_ribs.union(rib.rotate((0, 0, 0), (0, 0, 1), angle))

bellows_with_ribs = bellows_with_slots.union(combined_ribs)

pipe_radius = inner_radius + wall_thickness + pipe_extension
flange = (
    cq.Workplane("XY")
    .circle(pipe_radius)
    .extrude(flange_thickness)
)
flange = flange.faces(">Z").edges().chamfer(chamfer_size)

result = bellows_with_ribs.union(flange)
