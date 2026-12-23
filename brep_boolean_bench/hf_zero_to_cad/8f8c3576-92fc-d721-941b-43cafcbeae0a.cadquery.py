import cadquery as cq

# Dimensions
outer_length = 80.0
outer_width = 50.0
outer_height = 20.0
wall_thickness = 2.0
interior_fillet_radius = 1.0
hole_diameter = 2.0
hole_spacing_x = 10.0
hole_spacing_y = 12.0
num_holes_x = 5
num_holes_y = 3
tab_width = 12.0
tab_height = 8.0
tab_thickness = 3.0
tab_flex_cut_width = 1.0
tab_flex_cut_depth = 2.5
chamfer_distance = 0.5

result = (
    cq.Workplane('XY')
    .box(outer_length, outer_width, outer_height, centered=(True, True, False))
    .faces('>Z')
    .shell(-wall_thickness)
    .edges('|Z')
    .fillet(interior_fillet_radius)
    .edges('>X or <X or >Y or <Y')
    .chamfer(chamfer_distance)
    # Snap-fit tab on +X side
    .faces('>X')
    .workplane(centerOption='CenterOfMass')
    .rect(tab_width, tab_height)
    .extrude(tab_thickness)
    # Flex cut in tab
    .faces('>X and >Z')
    .workplane(offset=tab_thickness/2)
    .rect(tab_flex_cut_width, tab_height)
    .cutBlind(-tab_flex_cut_depth)
    # Clearance holes pattern on top face
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rarray(hole_spacing_x, hole_spacing_y, num_holes_x, num_holes_y)
    .hole(hole_diameter)
)
