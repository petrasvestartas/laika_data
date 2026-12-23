import cadquery as cq
import math

outer_diameter = 80.0
inner_diameter = 30.0
base_thickness = 10.0
rib_width = 5.0
rib_height = 4.0
fillet_radius = 1.5
belt_groove_width = 6.0
belt_groove_depth = 2.0
mount_hole_dia = 5.0
mount_hole_count = 4
mount_radius_offset = 10.0
key_slot_width = 4.0
key_slot_depth = 6.0
key_slot_length = 20.0

# Base cylinder
result = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .extrude(base_thickness)
)
# Peripheral rib created on top of base
rib = (
    cq.Workplane('XY')
    .workplane(offset=base_thickness)
    .circle((outer_diameter / 2) + rib_width)
    .extrude(rib_height)
)
result = result.union(rib)
# Fillet applied to all appropriate edges
result = result.edges().fillet(fillet_radius)
# Central through‑hole
result = result.faces('<Z').workplane().hole(inner_diameter)
# Belt groove cut near middle of rib height
groove_radius = (outer_diameter / 2) + rib_width - (belt_groove_width / 2)
result = (
    result
    .workplane(offset=base_thickness + rib_height / 2)
    .circle(groove_radius)
    .cutBlind(-belt_groove_depth)
)
# Mounting holes pattern on bottom face
mount_radius = (outer_diameter / 2) - mount_radius_offset
points = []
for i in range(mount_hole_count):
    angle = 2 * math.pi * i / mount_hole_count
    points.append((mount_radius * math.cos(angle), mount_radius * math.sin(angle)))
result = (
    result
    .faces('<Z')
    .workplane()
    .pushPoints(points)
    .hole(mount_hole_dia)
)
# Key slot cut on the +X side using a rectangular prism
slot = (
    cq.Workplane('YZ')
    .rect(key_slot_width, key_slot_length)
    .extrude(key_slot_depth)
    .translate((outer_diameter / 2 + rib_width - key_slot_depth / 2, 0, base_thickness / 2))
)
result = result.cut(slot)
