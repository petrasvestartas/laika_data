import cadquery as cq

# Parameters
rail_length = 100.0
rail_height = 30.0
rail_thickness = 10.0
flange_width = 20.0
rib_height = 8.0
rib_width = 4.0
rib_spacing = 12.0
counterbore_dia = 8.0
counterbore_big_dia = 12.0
counterbore_depth = 5.0
counterbore_position = 30.0
fillet_radius = 2.0

# Base rail profile
profile = cq.Sketch().polygon([
    (0, 0),
    (rail_thickness, 0),
    (rail_thickness, rail_height),
    (rail_thickness + flange_width, rail_height),
    (rail_thickness + flange_width, 0),
])
base = cq.Workplane('XY').add(profile).extrude(rail_length)

# Ribbed side wall (ribs on inner side wall)
rib_count = int(rail_length / rib_spacing)
side_ribs = (
    base.faces('>X')
    .workplane()
    .center(rib_width/2, rib_height/2)
    .rect(rib_width, rib_height)
    .rarray(0, rib_spacing, 1, rib_count)
    .extrude(rib_width)
)
rail_with_ribs = base.union(side_ribs)

# Counterbore on top flange
cb = (
    rail_with_ribs.faces('>Y')
    .workplane()
    .center(counterbore_position - rail_length/2, 0)
    .hole(counterbore_dia)
    .center(0, 0)
    .circle(counterbore_big_dia/2)
    .cutBlind(counterbore_depth)
)

# Filleted bottom edge (edges parallel to Z at the bottom side)
result = cb.edges('|Z and <Y').fillet(fillet_radius)
