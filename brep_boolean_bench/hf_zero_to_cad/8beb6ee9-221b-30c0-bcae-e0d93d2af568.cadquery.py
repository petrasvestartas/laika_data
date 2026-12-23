import cadquery as cq

outer_diameter = 80
shroud_length = 60
wall_thickness = 4
rib_count = 6
rib_thickness = 2.5
rib_height = 12
rib_overlap_factor = 0.6
rib_axial_clearance = 6
vent_slot_width = 30
vent_slot_height = wall_thickness + 2
vent_slot_thickness = 1.5
vent_slot_angle = 45

outer_radius = outer_diameter / 2.0
inner_radius = outer_radius - wall_thickness
rib_overlap = wall_thickness * rib_overlap_factor
axial_length = shroud_length - 2 * rib_axial_clearance

outer_cyl = cq.Workplane("XY").circle(outer_radius).extrude(shroud_length)
inner_cyl = cq.Workplane("XY").circle(inner_radius).extrude(shroud_length)
shroud = outer_cyl.cut(inner_cyl)

rib_center_x = inner_radius - rib_overlap + rib_height / 2.0
rib_block = (
    cq.Workplane("XY")
    .box(rib_thickness, rib_height, axial_length)
    .translate((rib_center_x, 0, 0))
)

ribs = cq.Workplane("XY")
for i in range(rib_count):
    angle = i * 360.0 / rib_count
    ribs = ribs.union(rib_block.rotate((0, 0, 0), (0, 0, 1), angle))

shroud = shroud.union(ribs)

slot_block = (
    cq.Workplane("XY")
    .box(vent_slot_thickness, vent_slot_height, vent_slot_width)
    .translate((outer_radius - wall_thickness/2.0, 0, 0))
)

slot1 = slot_block.rotate((0, 0, 0), (0, 0, 1), vent_slot_angle)
slot2 = slot_block.rotate((0, 0, 0), (0, 0, 1), vent_slot_angle + 180)

shroud = shroud.cut(slot1)
shroud = shroud.cut(slot2)

result = shroud
