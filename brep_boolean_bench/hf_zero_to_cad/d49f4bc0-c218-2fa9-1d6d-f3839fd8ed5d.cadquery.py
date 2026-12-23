import cadquery as cq

pulley_outer_dia = 80.0
pulley_width = 15.0
hub_dia = 30.0
rib_height = 5.0
rib_width = 2.0
groove_depth = 3.0
groove_width = 5.0
groove_clearance = 5.0
bolt_hole_dia = 5.0
cbore_dia = 9.0
cbore_depth = 4.0
set_screw_slot_length = 12.0
set_screw_slot_width = 3.0
tab_width = 8.0
tab_length = 30.0
chamfer_size = 0.8

main_disc = (
    cq.Workplane("XY")
    .circle(pulley_outer_dia / 2)
    .extrude(pulley_width)
)

tab = (
    cq.Workplane("XY")
    .rect(tab_width, tab_length)
    .extrude(pulley_width)
    .translate((pulley_outer_dia / 2 + tab_width / 2, 0, 0))
)
base = main_disc.union(tab)

rib = (
    cq.Workplane("XY")
    .circle(pulley_outer_dia / 2 + rib_height)
    .circle(pulley_outer_dia / 2)
    .extrude(pulley_width)
)

hub_hole = (
    cq.Workplane("XY")
    .circle(hub_dia / 2)
    .extrude(pulley_width)
)
set_screw_slot = (
    cq.Workplane("XY")
    .rect(set_screw_slot_length, set_screw_slot_width)
    .extrude(pulley_width)
)

result = (
    base.union(rib)
    .cut(hub_hole)
    .cut(set_screw_slot)
    .faces(">Z")
    .workplane()
    .rect(pulley_outer_dia - 2 * groove_clearance, groove_width)
    .cutBlind(-groove_depth)
    .faces(">Z")
    .workplane()
    .center(0, 0)
    .polarArray(radius=hub_dia / 3, startAngle=0, count=2, angle=180)
    .cboreHole(bolt_hole_dia, cbore_dia, cbore_depth)
    .edges("|Z")
    .chamfer(chamfer_size)
)
