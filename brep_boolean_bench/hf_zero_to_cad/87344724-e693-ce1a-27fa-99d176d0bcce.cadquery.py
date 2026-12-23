import cadquery as cq
import math
outer_radius = 40
inner_radius = 20
height = 60
chamfer_dist = 2
groove_width = 4
groove_depth = 6
groove_radius = outer_radius - 5
hex_flat_to_flat = 12
hex_depth = 10
mid_height = height / 2
hex_circumradius = hex_flat_to_flat / math.sqrt(3)
base = (
    cq.Workplane("XY")
    .moveTo(inner_radius, 0)
    .lineTo(inner_radius, height - 15)
    .lineTo(outer_radius - 10, height - 5)
    .lineTo(outer_radius, height)
    .lineTo(outer_radius, 0)
    .close()
    .revolve()
)
hex_prism = (
    cq.Workplane("XY")
    .polygon(6, hex_flat_to_flat)
    .extrude(hex_depth)
    .translate((inner_radius - hex_circumradius, 0, mid_height - hex_depth/2))
)
with_hex = base.union(hex_prism)
with_groove = (
    with_hex
    .faces(">Z")
    .workplane()
    .circle(groove_radius)
    .circle(groove_radius - groove_width)
    .cutBlind(-groove_depth)
)
result = with_groove
