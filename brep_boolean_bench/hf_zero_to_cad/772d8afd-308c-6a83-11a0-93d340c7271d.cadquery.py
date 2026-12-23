import cadquery as cq

leaf_total_length = 70
leaf_width = 30
leaf_thickness = 5
tab_length = 15
rib_extra_height = 2
rib_width = leaf_width * 0.6
slot_length = leaf_total_length * 0.4
slot_width = leaf_width * 0.2
hole_diameter = 4
hole_spacing = 12
chamfer_dist = 1

body_length = leaf_total_length - 2 * tab_length
left_tab_center_x = - (body_length / 2 + tab_length / 2)
right_tab_center_x = (body_length / 2 + tab_length / 2)

base_plate = (
    cq.Workplane("XY")
    .rect(leaf_total_length, leaf_width)
    .extrude(leaf_thickness)
)

slot_cut = (
    cq.Workplane("XY")
    .rect(slot_length, slot_width)
    .extrude(-leaf_thickness)
)

part = base_plate.cut(slot_cut)

rib = (
    cq.Workplane("XY")
    .workplane(offset=leaf_thickness)
    .rect(rib_width, leaf_width)
    .extrude(rib_extra_height)
)

rib_step = (
    cq.Workplane("XY")
    .workplane(offset=leaf_thickness + rib_extra_height)
    .rect(rib_width * 0.5, leaf_width * 0.5)
    .extrude(-rib_extra_height)
)

rib = rib.cut(rib_step)

part = part.union(rib)

hole_positions = [
    (left_tab_center_x, -hole_spacing / 2),
    (left_tab_center_x, hole_spacing / 2),
    (right_tab_center_x, -hole_spacing / 2),
    (right_tab_center_x, hole_spacing / 2),
]
part = (
    part.faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

part = part.faces(">Z").edges().chamfer(chamfer_dist)

result = part
