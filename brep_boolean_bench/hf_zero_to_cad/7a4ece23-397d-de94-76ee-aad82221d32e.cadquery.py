import cadquery as cq

# Parameters
block_length = 80.0
block_width = 60.0
block_thickness = 15.0
pocket_length = 40.0
pocket_width = 30.0
pocket_depth = 10.0
pocket_circular_dia = 20.0
clearance_hole_dia = 5.0
clearance_spacing_x = 20.0
clearance_spacing_y = 20.0
edge_fillet_radius = 2.0
top_chamfer = 0.8
corner_padding = 12.0
cbore_radius = 2.5
cbore_outer_radius = 5.0
cbore_depth = 2.0

# Base block
result = (
    cq.Workplane("XY")
    .box(block_length, block_width, block_thickness)
    # Rectangular pocket with central circular cutout
    .faces(">Z").workplane()
    .rect(pocket_length, pocket_width, forConstruction=True)
    .circle(pocket_circular_dia / 2)
    .cutBlind(pocket_depth)
    # Six clearance holes (2 rows x 3 columns)
    .faces(">Z").workplane()
    .pushPoints([
        (-clearance_spacing_x, -clearance_spacing_y),
        (0, -clearance_spacing_y),
        (clearance_spacing_x, -clearance_spacing_y),
        (-clearance_spacing_x, clearance_spacing_y),
        (0, clearance_spacing_y),
        (clearance_spacing_x, clearance_spacing_y),
    ])
    .hole(clearance_hole_dia)
    # Counterbore corner holes
    .faces(">Z").workplane()
    .rect(block_length - corner_padding, block_width - corner_padding, forConstruction=True)
    .vertices()
    .cboreHole(cbore_radius, cbore_outer_radius, cbore_depth)
    # Fillet vertical edges
    .edges("|Z").fillet(edge_fillet_radius)
    # Chamfer top edges
    .faces(">Z").chamfer(top_chamfer)
)
