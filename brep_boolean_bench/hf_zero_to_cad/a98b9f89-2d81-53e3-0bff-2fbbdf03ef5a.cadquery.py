import cadquery as cq
import math

# Dimensions (max 100 units)
knob_outer_radius = 30.0
knob_height = 15.0
flat_side_width = 40.0
shaft_radius = 8.0
shaft_depth = 20.0
key_slot_width = 5.0
key_slot_length = 12.0
sensor_pocket_radius = 4.0
sensor_pocket_depth = 5.0
sensor_angle_deg = 30.0
chamfer_distance = 1.0
rib_thickness = 2.0
rib_height = 5.0

# Base knob: cylinder
knob = (
    cq.Workplane("XY")
    .circle(knob_outer_radius)
    .extrude(knob_height)
    .tag("knob_body")
)

# Flat side cut on +Y side using transformed workplane
flat_side = (
    knob
    .transformed(offset=cq.Vector(0, knob_outer_radius, 0))
    .rect(flat_side_width, knob_height)
    .cutBlind(-knob_outer_radius * 2)
)

# Central shaft through hole (aligned with Z)
shaft_hole = (
    flat_side
    .workplaneFromTagged("knob_body")
    .circle(shaft_radius)
    .cutBlind(-shaft_depth)
)

# Key slot on top surface using transformed workplane at top Z
key_slot = (
    shaft_hole
    .transformed(offset=cq.Vector(0, 0, knob_height))
    .rect(key_slot_length, key_slot_width)
    .cutBlind(-shaft_depth)
)

# Sensor pocket defined as separate cutter and subtracted
angle_rad = math.radians(sensor_angle_deg)
offset_x = (knob_outer_radius * 0.7) * math.cos(angle_rad)
offset_y = (knob_outer_radius * 0.7) * math.sin(angle_rad)

sensor_cutter = (
    cq.Workplane("XY")
    .transformed(offset=cq.Vector(0, 0, knob_height / 2))
    .center(offset_x, offset_y)
    .circle(sensor_pocket_radius)
    .extrude(-sensor_pocket_depth)
)

sensor_pocket = key_slot.cut(sensor_cutter)

# Reinforcement rib created independently and positioned below knob
rib = (
    cq.Workplane("XY")
    .rect(knob_outer_radius * 1.8, rib_thickness)
    .extrude(rib_height)
    .translate((0, 0, -rib_height))
)

# Apply chamfer to outer vertical edges before adding rib
chamfered = (
    sensor_pocket
    .edges("|Z")
    .chamfer(chamfer_distance)
)

# Assemble final part
result = chamfered.union(rib)
