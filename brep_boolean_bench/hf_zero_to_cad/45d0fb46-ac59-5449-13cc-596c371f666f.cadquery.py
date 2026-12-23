import cadquery as cq

# Dimensions (max 100 units)
outer_radius_base = 30.0
outer_radius_top = 45.0
knob_height = 60.0
shaft_radius = 12.0
set_screw_diameter = 5.0
set_screw_depth = 8.0
knurl_diameter = 4.0
knurl_depth = 2.0
knurl_count = 24
chamfer_distance = 2.0

# Base outer tapered shape using Solid.makeCone
outer_cone = cq.Workplane('XY').add(cq.Solid.makeCone(outer_radius_base, outer_radius_top, knob_height))
# Central shaft
inner_cyl = cq.Workplane('XY').circle(shaft_radius).extrude(knob_height)
# Combine
base = outer_cone.union(inner_cyl)

# Set screw pocket (recessed cylindrical pocket on side)
# Position at mid radius
pocket_offset = (outer_radius_base + outer_radius_top) / 2.0
set_screw = (
    cq.Workplane('XY')
    .center(pocket_offset, 0)
    .circle(set_screw_diameter / 2.0)
    .extrude(-set_screw_depth)
)
base = base.cut(set_screw)

# Knurl texture via patterned cut rectangles around outer surface
knurl_pattern = (
    cq.Workplane('XY')
    .center(outer_radius_top - knurl_depth / 2.0, 0)
    .rect(knurl_depth, knurl_diameter)
    .polarArray(count=knurl_count, radius=outer_radius_top - knurl_depth / 2.0, startAngle=0, angle=360)
    .extrude(knob_height)
)
base = base.cut(knurl_pattern)

# Add chamfer to top edge for safety
result = base.edges('>Z').chamfer(chamfer_distance)
