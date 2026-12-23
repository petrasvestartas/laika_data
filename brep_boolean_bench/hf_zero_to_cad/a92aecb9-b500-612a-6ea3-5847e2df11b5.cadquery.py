import cadquery as cq

# Parameters
cap_outer_diameter_bottom = 80.0
cap_outer_diameter_top = 40.0
cap_height = 30.0
wall_thickness = 5.0
inner_diameter_bottom = cap_outer_diameter_bottom - 2 * wall_thickness
inner_diameter_top = cap_outer_diameter_top - 2 * wall_thickness
counterbore_diameter = 8.0
through_hole_diameter = 5.0
counterbore_depth = 4.0
counterbore_count = 6
counterbore_radius = (cap_outer_diameter_bottom / 2) - wall_thickness - 10.0
chamfer_distance = 0.5
rib_width = 5.0
rib_height = 6.0
rib_count = int(cap_outer_diameter_bottom / 20)
rib_mid_z = cap_height / 2
rib_radius = ((cap_outer_diameter_bottom + cap_outer_diameter_top) / 4) - wall_thickness / 2

# Outer loft profile (conical cap)
outer_loft = (
    cq.Workplane("XY")
    .circle(cap_outer_diameter_bottom / 2)
    .workplane(offset=cap_height)
    .circle(cap_outer_diameter_top / 2)
    .loft(combine=False)
)

# Inner cavity loft (wall thickness)
inner_loft = (
    cq.Workplane("XY")
    .circle(inner_diameter_bottom / 2)
    .workplane(offset=cap_height)
    .circle(inner_diameter_top / 2)
    .loft(combine=False)
)

# Create cap body by subtracting inner cavity
cap_body = outer_loft.cut(inner_loft)

# Counterbore array (shallow large-diameter cut)
counterbore_tool = (
    cq.Workplane("XY")
    .polarArray(counterbore_radius, 0, 360, counterbore_count)
    .circle(counterbore_diameter / 2)
    .extrude(-counterbore_depth)
)
cap_body = cap_body.cut(counterbore_tool)

# Through-hole array (small diameter full depth)
through_hole_tool = (
    cq.Workplane("XY")
    .polarArray(counterbore_radius, 0, 360, counterbore_count)
    .circle(through_hole_diameter / 2)
    .extrude(-cap_height * 2)
)
cap_body = cap_body.cut(through_hole_tool)

# Internal ribs for reinforcement (radial pattern inside cavity)
rib_pattern = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, rib_mid_z))
    .polarArray(rib_radius, 0, 360, rib_count)
    .rect(rib_width, rib_height)
    .extrude(-rib_height)
)
cap_body = cap_body.union(rib_pattern)

# Chamfer bottom edge for safety
cap_body = cap_body.faces("<Z").edges().chamfer(chamfer_distance)

result = cap_body