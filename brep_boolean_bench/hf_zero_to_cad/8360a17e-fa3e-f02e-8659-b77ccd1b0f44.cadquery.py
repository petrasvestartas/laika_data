import cadquery as cq

head_width = 70
head_height = 30
head_depth = 10
wall_thickness = 0.6
fillet_radius = 2.5
chamfer_distance = 0.5
central_hole_diameter = 6
side_rib_width = 10
side_rib_depth = 4

def firstSolid(self):
    return self.newObject([self.findSolid()])

cq.Workplane.firstSolid = firstSolid

# Base knob body with rounded rectangular head
base = (
    cq.Workplane('XY')
    .center(0, 0)
    .rect(head_width, head_height)
    .extrude(head_depth)
    .faces('>Z')
    .workplane()
    .rect(head_width - 2*wall_thickness, head_height - 2*wall_thickness)
    .cutBlind(head_depth - wall_thickness)
)

# Fillet side walls
filleted = (
    base.firstSolid()
    .edges('|Z')
    .fillet(fillet_radius)
)

# Chamfer bottom edge for easier insertion
chamfered = (
    filleted.firstSolid()
    .faces('<Z')
    .edges('|Y')
    .chamfer(chamfer_distance)
)

# Central blind hole
with_hole = (
    chamfered.firstSolid()
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .circle(central_hole_diameter/2)
    .cutBlind(head_depth/2)
)

# Side rib for guidance on sliding motion
rib = (
    cq.Workplane('XY')
    .center(head_width/2 - side_rib_width/2, 0)
    .rect(side_rib_width, head_height - 2*wall_thickness)
    .extrude(side_rib_depth)
    .translate((0, 0, head_depth/2))
)

# Combine rib with main body
result = (
    with_hole.union(rib)
)
