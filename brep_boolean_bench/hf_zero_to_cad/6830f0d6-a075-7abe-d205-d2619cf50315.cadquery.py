import cadquery as cq

bracket_length = 80
bracket_width = 40
bracket_thickness = 10
flange_height = 15
flange_thickness = 6
edge_clearance = 5
pilot_hole_diameter = 5
pilot_hole_offset = 20
rib_height = 8
rib_width = 5
rib_offset = 12
slot_width = 4
slot_length = 20
slot_spacing = 25
chamfer_size = 1

base = (
    cq.Workplane('XY')
    .rect(bracket_length, bracket_width)
    .extrude(bracket_thickness)
)

rib = (
    base.faces('>Z')
    .workplane()
    .center(0, -bracket_width/2 + rib_offset)
    .rect(rib_width, rib_height)
    .extrude(rib_height)
)

bracket_with_rib = base.union(rib)

slots = (
    bracket_with_rib.faces('>Y')
    .workplane()
    .rarray(slot_spacing, 0, 3, 1)
    .rect(slot_width, slot_length)
    .cutBlind(bracket_thickness)
)

flange = (
    slots.faces('>Y')
    .workplane()
    .rect(bracket_length - 2*edge_clearance, flange_height)
    .extrude(flange_thickness)
)

with_flange = slots.union(flange)

with_hole = (
    with_flange.faces('>Y')
    .workplane()
    .center(pilot_hole_offset - bracket_length/2, flange_height/2)
    .hole(pilot_hole_diameter)
)

result = with_hole.faces('>Y').edges().chamfer(chamfer_size, chamfer_size)
result = result.faces('>Z').edges().chamfer(chamfer_size, chamfer_size)
