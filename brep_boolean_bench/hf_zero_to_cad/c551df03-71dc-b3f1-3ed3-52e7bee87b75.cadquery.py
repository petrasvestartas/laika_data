import cadquery as cq

# Dimensions
leg_a = 80.0
leg_b = 60.0
bracket_thickness = 10.0
inner_radius = 5.0
extrude_depth = 12.0
chamfer_size = 2.0
clearance_hole_dia = 5.5
hole_margin = 10.0
rib_width = 6.0
rib_length = 30.0
rib_height = 6.0
pocket_width = 20.0
pocket_depth = 8.0
pocket_height = 6.0

# Base L‑profile sketch with a stepped inner corner
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(leg_a, 0)
    .lineTo(leg_a, bracket_thickness)
    .lineTo(bracket_thickness, bracket_thickness)
    .lineTo(bracket_thickness - inner_radius, bracket_thickness)
    .lineTo(bracket_thickness - inner_radius, bracket_thickness + inner_radius)
    .lineTo(bracket_thickness, bracket_thickness + inner_radius)
    .lineTo(0, leg_b)
    .close()
)

# Extrude to give depth
result = profile.extrude(extrude_depth)

# Apply 45° chamfer on outer edges (edges parallel to Z on the +X and +Y sides)
result = result.edges("|Z and (>X or >Y)").chamfer(chamfer_size)

# Add a reinforcing rib on the interior of the horizontal leg (bottom face)
rib = (
    result.faces("<Z").workplane()
    .moveTo(leg_a/2, bracket_thickness/2)
    .rect(rib_width, rib_length)
    .extrude(rib_height)
)
result = result.union(rib)

# Cut a rectangular pocket on the inner corner for weight reduction
pocket = (
    result.faces("<Z").workplane()
    .moveTo(bracket_thickness/2, bracket_thickness/2)
    .rect(pocket_width, pocket_depth)
    .extrude(-pocket_height)
)
result = result.cut(pocket)

# Drill five clearance holes on the top surface, centered in Y
available_length = leg_a - 2 * hole_margin
spacing = (available_length - clearance_hole_dia * 5) / 4
hole_positions = [hole_margin + clearance_hole_dia/2 + i * (clearance_hole_dia + spacing) for i in range(5)]
result = (
    result.workplane(offset=extrude_depth)
    .pushPoints([(x, bracket_thickness/2) for x in hole_positions])
    .hole(clearance_hole_dia)
)
