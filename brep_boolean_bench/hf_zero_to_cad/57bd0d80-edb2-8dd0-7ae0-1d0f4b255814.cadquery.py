import cadquery as cq

flange_diameter = 80.0
flange_thickness = 12.0
wall_thickness = 4.0
central_pocket_diameter = 30.0
central_pocket_depth = 20.0
blind_hole_diameter = 12.0
blind_hole_depth = 15.0
hole_center_radius = (central_pocket_diameter/2) - 8.0
outer_hole_diameter = 8.0
outer_hole_radius = flange_diameter/2 - 12.0
slot_length = 20.0
slot_width = 4.0
slot_spacing = 30.0
chamfer_size = 1.0

base = cq.Workplane("XY").circle(flange_diameter/2).extrude(flange_thickness)
inner = cq.Workplane("XY").circle(flange_diameter/2 - wall_thickness).extrude(flange_thickness)
flange = base.cut(inner)
central_pocket = flange.faces('>Z').workplane().circle(central_pocket_diameter/2).cutBlind(central_pocket_depth)
# blind holes in pocket floor
pocket_floor = central_pocket.faces('>Z').workplane(offset=-central_pocket_depth)
blind_holes = (
    pocket_floor
    .polarArray(radius=hole_center_radius, startAngle=0, count=3, angle=120)
    .circle(blind_hole_diameter/2)
    .cutBlind(blind_hole_depth)
)
# outer mounting holes
outer_holes = (
    blind_holes.faces('>Z').workplane()
    .polarArray(radius=outer_hole_radius, startAngle=0, count=4, angle=90)
    .circle(outer_hole_diameter/2)
    .cutBlind(flange_thickness)
)
# weight reduction slots on top face
slots = (
    outer_holes.faces('>Z').workplane()
    .pushPoints([(-slot_spacing/2, 0), (slot_spacing/2, 0)])
    .rect(slot_length, slot_width)
    .cutBlind(wall_thickness/2)
)
result = slots.edges().chamfer(chamfer_size)
