import cadquery as cq

tee_length = 80.0
pipe_diameter = 30.0
wall_thickness = 5.0
outer_r = pipe_diameter / 2.0
inner_r = outer_r - wall_thickness
flange_diameter = 70.0
flange_thickness = 8.0
lip_height = 4.0
lip_width = 10.0
fillet_radius = 2.0
chamfer_distance = 1.0
mounting_hole_dia = 5.0
mounting_hole_offset = 20.0

outer_cyl_x = (
    cq.Workplane("XY")
    .cylinder(tee_length, outer_r)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)
outer_cyl_y = (
    cq.Workplane("XY")
    .cylinder(tee_length, outer_r)
    .rotate((0, 0, 0), (1, 0, 0), 90)
)
tee_outer = outer_cyl_x.union(outer_cyl_y)

inner_cyl_x = (
    cq.Workplane("XY")
    .cylinder(tee_length + 2 * wall_thickness, inner_r)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)
inner_cyl_y = (
    cq.Workplane("XY")
    .cylinder(tee_length + 2 * wall_thickness, inner_r)
    .rotate((0, 0, 0), (1, 0, 0), 90)
)
inner_union = inner_cyl_x.union(inner_cyl_y)

tee_hollow = tee_outer.cut(inner_union)
tee_chamfered = (
    tee_hollow
    .faces(">X").edges().chamfer(chamfer_distance)
    .faces("<X").edges().chamfer(chamfer_distance)
    .faces(">Y").edges().chamfer(chamfer_distance)
    .faces("<Y").edges().chamfer(chamfer_distance)
)

flange = (
    cq.Workplane("XY")
    .cylinder(flange_thickness, flange_diameter / 2.0)
    .rotate((0, 0, 0), (0, 1, 0), 90)
    .translate((tee_length / 2.0 + flange_thickness / 2.0, 0, 0))
)
lip = (
    cq.Workplane("XY")
    .cylinder(lip_height, (flange_diameter / 2.0) - lip_width)
    .rotate((0, 0, 0), (0, 1, 0), 90)
    .translate((tee_length / 2.0 + lip_height / 2.0, 0, 0))
)
flange_with_lip = flange.union(lip)
flange_finned = flange_with_lip.faces(">X").edges().fillet(fillet_radius)

tee_with_flange = tee_chamfered.union(flange_finned)

hole_cyl = (
    cq.Workplane("XY")
    .cylinder(flange_thickness + 2 * lip_height, mounting_hole_dia / 2.0)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)
hole1 = hole_cyl.translate((tee_length / 2.0 + flange_thickness / 2.0 + lip_height, mounting_hole_offset, 0))
hole2 = hole_cyl.translate((tee_length / 2.0 + flange_thickness / 2.0 + lip_height, -mounting_hole_offset, 0))
result = tee_with_flange.cut(hole1).cut(hole2)
