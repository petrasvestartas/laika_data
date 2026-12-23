import cadquery as cq

outer_radius = 44.0
inner_radius = 36.0
wall_thickness = outer_radius - inner_radius
housing_height = 30.0
lip_height = 4.0
lip_chamfer = 1.0
vent_slot_center_z = housing_height / 2 - 5.0
vent_slot_height = 6.0
vent_slot_angle = 15.0
vent_slot_count = 8
slot_angle_increment = 360.0 / vent_slot_count

profile = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, 0)
    .lineTo(inner_radius, housing_height - lip_height)
    .lineTo(outer_radius, housing_height - lip_height)
    .threePointArc((outer_radius + 2.0, housing_height), (outer_radius, housing_height))
    .lineTo(inner_radius, housing_height)
    .close()
)

housing = profile.revolve()

housing = housing.edges().chamfer(lip_chamfer)

slot_wedge = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, vent_slot_center_z)
    .lineTo(inner_radius + wall_thickness + 0.2, vent_slot_center_z)
    .lineTo(inner_radius + wall_thickness + 0.2, vent_slot_center_z + vent_slot_height)
    .lineTo(inner_radius, vent_slot_center_z + vent_slot_height)
    .close()
    .revolve(angleDegrees=vent_slot_angle)
)

wedges = [slot_wedge.rotate((0, 0, 0), (0, 0, 1), i * slot_angle_increment) for i in range(vent_slot_count)]
slot_union = wedges[0]
for w in wedges[1:]:
    slot_union = slot_union.union(w)

result = housing.cut(slot_union)
