import cadquery as cq

# Parameters
base_length = 80.0
base_width = 30.0
thickness = 3.0
corner_radius = 2.0
chamfer_dist = 0.5
hole_diameter = 4.0
hole_spacing = 12.0
num_holes = 6
tab_height = 15.0

# Base plate
base = (
    cq.Workplane('XY')
    .rect(base_length, base_width)
    .extrude(thickness)
)

# Folded tab extending upward from the right side
tab = (
    cq.Workplane('XY')
    .rect(thickness, base_width)
    .extrude(tab_height)
    .translate((base_length/2 + thickness/2, 0, 0))
    .edges('|Z')
    .chamfer(chamfer_dist)
)

# Combine base and tab
result = base.union(tab)

# Add six holes pattern on the flat portion of the clip
hole_x_positions = [-base_length/3, base_length/3]
hole_y_positions = [-hole_spacing, 0, hole_spacing]
points = [(x, y) for x in hole_x_positions for y in hole_y_positions]
result = (
    result
    .faces('>Z')
    .workplane()
    .pushPoints(points)
    .hole(hole_diameter)
)

# Rounded internal corner using a cylindrical cut
corner_cut = (
    cq.Workplane('XY')
    .cylinder(base_width, corner_radius)
    .rotate((0, 0, 0), (0, 1, 0), 90)
    .translate((base_length/2, 0, thickness/2))
)
result = result.cut(corner_cut)
