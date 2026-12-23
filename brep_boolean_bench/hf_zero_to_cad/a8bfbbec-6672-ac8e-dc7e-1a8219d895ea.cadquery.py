
import cadquery as cq

bracket_width = 80.0
bracket_height = 50.0
bracket_thickness = 5.0
rib_width = 30.0
rib_height = 20.0
rib_depth = 2.0
hole_diameter = 8.0
hole_clearance = 10.0
hole_cbore_depth = 2.0
hole_offset_x = 0.0
hole_offset_y = -10.0
fillet_radius = 1.0
gusset_length = 25.0
gusset_thickness = 3.0

# Base plate
base = (
    cq.Workplane("XY")
    .rect(bracket_width, bracket_height)
    .extrude(bracket_thickness)
)
# Recessed rib pocket on top surface
rib_pocket = (
    base.faces(">Z")
    .workplane()
    .rect(rib_width, rib_height)
    .cutBlind(-rib_depth)
)
# Through hole with countersink
hole = (
    rib_pocket.faces(">Z")
    .workplane()
    .center(hole_offset_x, hole_offset_y)
    .cboreHole(hole_clearance, hole_diameter, hole_cbore_depth)
)
# Add fillet to inner top edges of rib pocket
filleted = (
    hole.edges("(|Z) and (>X and <Y)")
    .fillet(fillet_radius)
)
# Add triangular gusset on side face
gusset = (
    filleted.faces("<X")
    .workplane(centerOption='CenterOfBoundBox')
    .move(0, -(bracket_height/2))
    .line(gusset_length/2, 0)
    .line(0, bracket_height)
    .close()
    .extrude(gusset_thickness)
)
result = gusset
