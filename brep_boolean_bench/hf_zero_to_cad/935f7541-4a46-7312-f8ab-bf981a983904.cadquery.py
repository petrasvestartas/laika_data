import cadquery as cq

flange_base_radius = 35
flange_thickness = 8
lip1_height = 4
lip1_outer_radius = 45
lip2_height = 6
lip2_outer_radius = 55
pocket_radius = 12
pocket_depth = 6
boss_radius = 8
boss_height = 3
hole_diameter = 5
hole_circle_radius = 30
hole_count = 12
counterbore_radius = 8
counterbore_depth = 1.5
chamfer_distance = 1

total_height = flange_thickness + lip1_height + lip2_height

profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(flange_base_radius, 0)
    .lineTo(flange_base_radius, flange_thickness)
    .lineTo(lip1_outer_radius, flange_thickness)
    .lineTo(lip1_outer_radius, flange_thickness + lip1_height)
    .lineTo(lip2_outer_radius, flange_thickness + lip1_height)
    .lineTo(lip2_outer_radius, total_height)
    .lineTo(0, total_height)
    .close()
)

solid = profile.revolve()

pocket_cut = solid.faces(">Z").workplane().circle(pocket_radius).cutBlind(pocket_depth)

boss = pocket_cut.faces(">Z").workplane().circle(boss_radius).extrude(boss_height)

holes = boss.faces(">Z").workplane().polarArray(radius=hole_circle_radius, count=hole_count, startAngle=0, angle=360).hole(hole_diameter)

counterbore = holes.faces(">Z").workplane().polarArray(radius=hole_circle_radius, count=hole_count, startAngle=0, angle=360).circle(counterbore_radius).cutBlind(counterbore_depth)

result = counterbore.faces(">Z").edges().chamfer(chamfer_distance)
