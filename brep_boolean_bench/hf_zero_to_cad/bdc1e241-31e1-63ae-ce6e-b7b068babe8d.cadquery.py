import cadquery as cq
import math

# Parameters
outer_radius = 45.0
inner_radius = 15.0
plate_thickness = 8.0
mount_hole_radius = 5.0
mount_hole_chamfer = 0.2
slot_width = 5.0
slot_length = outer_radius - inner_radius - 5.0
num_slots = 6
rib_height = 2.0
rib_width = 5.0

# Base ring profile and revolve
base_profile = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, plate_thickness)
    .lineTo(inner_radius, plate_thickness)
    .close()
)
base_solid = base_profile.revolve(360)

# Reinforcement rib at outer edge
rib_profile = (
    cq.Workplane("XZ")
    .moveTo(outer_radius - rib_width, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, rib_height)
    .lineTo(outer_radius - rib_width, rib_height)
    .close()
)
rib_solid = rib_profile.revolve(360)

# Combine base and rib
combined = base_solid.union(rib_solid)

# Central mounting hole (cut through)
mount_hole = (
    cq.Workplane("XY")
    .circle(mount_hole_radius)
    .extrude(plate_thickness + 2)
)
combined = combined.cut(mount_hole)

# Single slot positioned at radius
slot_center_radius = outer_radius - slot_length / 2.0
slot_base = (
    cq.Workplane("XY")
    .center(slot_center_radius, 0)
    .rect(slot_length, slot_width)
    .extrude(plate_thickness + 2)
)

# Pattern slots by rotation
angle_step = 360.0 / num_slots
slots_union = slot_base
for i in range(1, num_slots):
    rotated = slot_base.rotate((0, 0, 0), (0, 0, 1), i * angle_step)
    slots_union = slots_union.union(rotated)

combined = combined.cut(slots_union)

# Chamfer on mounting hole edges (vertical)
combined = combined.edges("|Z").chamfer(mount_hole_chamfer)

result = combined