import cadquery as cq

# Dimensions (max 100 units)
bracket_width = 80.0            # X dimension
bracket_height = 40.0           # Z dimension
bracket_thickness = 6.0        # Y thickness
pocket_width = 50.0
pocket_height = 20.0
pocket_depth = 4.0
hole_diameter = 6.0
counterbore_diameter = 12.0
counterbore_depth = 2.0
chamfer_size = 0.8
tab_width = 10.0
tab_height = 15.0
tab_thickness = 4.0
rib_width = 8.0
rib_height = 20.0
rib_thickness = 3.0
gusset_width = 20.0
gusset_length = 30.0
gusset_thickness = 3.0

# Base plate
result = (
    cq.Workplane("XY")
    .rect(bracket_width, bracket_height)
    .extrude(bracket_thickness)
)

# Side mounting tabs (left & right)
result = (
    result
    .faces("<Y")
    .workplane()
    .pushPoints([(-bracket_width/2 + tab_width/2, 0), (bracket_width/2 - tab_width/2, 0)])
    .rect(tab_width, tab_height)
    .extrude(tab_thickness)
)

# Rear rib for stiffness (centered on back side)
result = (
    result
    .faces(">Y")
    .workplane()
    .center(0, 0)
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
)

# Chamfer outer edges of front face before adding pocket and holes
result = (
    result
    .faces(">Y")
    .edges()
    .filter(lambda e: e.Length() > 1.0)
    .chamfer(chamfer_size)
)

# Rectangular pocket on front face
result = (
    result
    .faces(">Y")
    .workplane()
    .rect(pocket_width, pocket_height)
    .cutBlind(-pocket_depth)
)

# Four countersunk holes in a 2x2 array within pocket
hole_spacing_x = pocket_width/2
hole_spacing_z = pocket_height/2
result = (
    result
    .faces(">Y")
    .workplane()
    .rarray(hole_spacing_x, hole_spacing_z, 2, 2)
    .cboreHole(hole_diameter, counterbore_diameter, counterbore_depth)
)

# Gusset reinforcement on the left side (centered on that face)
result = (
    result
    .faces("<X")
    .workplane(centerOption='CenterOfBoundBox')
    .rect(gusset_width, gusset_length)
    .extrude(gusset_thickness)
)

assert result.val().Volume() > 0
