import cadquery as cq

# Parameters
outer_width = 70.0
outer_height = 30.0
base_thickness = 8.0
slot_width = 6.0
slot_depth = 12.0
slot_offset = 15.0
tab_width = 12.0
tab_height = 10.0
tab_thickness = 4.0
central_hole_dia = 5.0
fillet_radius = 2.0
chamfer_distance = 0.8

# Helper to get underlying solid for edge operations
def firstSolid(self):
    return self.newObject([self.findSolid()])

cq.Workplane.firstSolid = firstSolid

result = (
    cq.Workplane('XZ')
    .rect(outer_width, outer_height)
    .extrude(base_thickness)
    .faces('>Y')
    .workplane()
    .center(-outer_width/2 + slot_offset, 0)
    .rect(slot_depth, slot_width)
    .cutBlind(-base_thickness)
    .center(outer_width/2 - tab_width/2, outer_height/2 - tab_height/2)
    .rect(tab_width, tab_height)
    .extrude(tab_thickness)
    .faces('>Y')
    .workplane()
    .center(0, 0)
    .circle(central_hole_dia/2)
    .cutThruAll()
    .firstSolid()
    .edges('|Y')
    .fillet(fillet_radius)
    .firstSolid()
    .faces('<Y')
    .edges()
    .chamfer(chamfer_distance)
)
