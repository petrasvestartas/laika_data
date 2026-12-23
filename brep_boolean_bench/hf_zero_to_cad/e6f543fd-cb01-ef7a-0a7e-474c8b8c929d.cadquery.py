import cadquery as cq

flange_outer_radius = 45.0
flange_thickness = 10.0
base_thickness = 5.0
boss_radius = 15.0
boss_height = 20.0
fillet_radius = 5.0
chamfer_size = 2.0
hole_diameter = 8.0
head_diameter = 12.0
countersink_angle = 82.0
hole_spacing = 30.0
pocket_depth = 6.0
pocket_width = 20.0
pocket_height = 30.0
relief_radius = 5.0
relief_depth = 8.0

profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(0, base_thickness)
    .lineTo(boss_radius, base_thickness)
    .lineTo(boss_radius, base_thickness + boss_height)
    .lineTo(flange_outer_radius - fillet_radius, base_thickness + boss_height)
    .threePointArc((flange_outer_radius, base_thickness + boss_height), (flange_outer_radius, base_thickness + boss_height - fillet_radius))
    .lineTo(flange_outer_radius, base_thickness + boss_height - flange_thickness)
    .lineTo(0, base_thickness + boss_height - flange_thickness)
    .close()
)

solid = profile.revolve()

solid = solid.edges("<Z").chamfer(chamfer_size)

result = (
    solid
    .faces(">Z")
    .workplane()
    .rarray(hole_spacing, hole_spacing, 2, 2)
    .cskHole(hole_diameter, head_diameter, countersink_angle)
)

result = (
    result
    .faces("<Z")
    .workplane()
    .rect(pocket_width, pocket_height)
    .cutBlind(-pocket_depth)
)

result = (
    result
    .faces(">Z")
    .workplane()
    .circle(relief_radius)
    .cutBlind(-relief_depth)
)
