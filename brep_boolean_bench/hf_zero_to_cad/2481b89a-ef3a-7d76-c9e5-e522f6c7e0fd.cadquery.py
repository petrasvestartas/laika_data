import cadquery as cq

bracket_width = 70.0
bracket_height = 40.0
bracket_thickness = 8.0
edge_clearance = 5.0
central_hole_dia = 12.0
bolt_hole_dia = 5.0
bolt_head_dia = 8.5
bolt_head_angle = 90.0
bolt_circle_radius = 20.0
bolt_count = 5
rib_extra_height = 2.0
rib_width = bracket_width - 2 * edge_clearance
rib_depth = 6.0
rib_draft_angle = 5.0
outer_chamfer = 0.5

# Base plate
base = (
    cq.Workplane("XY")
    .rect(bracket_width, bracket_height)
    .extrude(bracket_thickness)
)

# Central through hole
with_central_hole = base.faces(">Z").workplane().hole(central_hole_dia)

# Relief rib on top face with draft
rib = (
    with_central_hole.faces(">Z").workplane()
    .rect(rib_width, rib_depth)
    .extrude(rib_extra_height, taper=rib_draft_angle)
)

# Bolt pattern with countersink holes
bolt_pattern = (
    rib.faces(">Z").workplane()
    .polarArray(bolt_circle_radius, startAngle=0, angle=360, count=bolt_count)
    .cskHole(bolt_hole_dia, bolt_head_dia, bolt_head_angle)
)

# Final outer chamfer on all outer edges
result = bolt_pattern.edges("|Z").chamfer(outer_chamfer)
