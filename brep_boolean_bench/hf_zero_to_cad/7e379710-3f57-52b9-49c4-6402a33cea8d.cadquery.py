import cadquery as cq

outer_diameter = 80.0
plate_thickness = 8.0
central_hole_diameter = 12.0
countersink_angle = 82.0
mid_groove_radius = 30.0
mid_groove_width = 6.0
mid_groove_depth = 2.0
edge_chamfer = 1.0
mounting_hole_diameter = 4.0
mounting_hole_count = 6
edge_clearance = 5.0
boss_radius = 10.0
boss_height = 3.0
relief_pocket_radius = 15.0
relief_pocket_depth = 1.5

outer_radius = outer_diameter / 2.0
mid_groove_inner_radius = mid_groove_radius - mid_groove_width / 2.0
mid_groove_outer_radius = mid_groove_radius + mid_groove_width / 2.0
mounting_radius = outer_radius - edge_clearance - mounting_hole_diameter / 2.0

base = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(plate_thickness)
)

result = (
    base
    .faces(">Z")
    .workplane()
    .cskHole(central_hole_diameter, countersink_angle, plate_thickness)
    .workplane(offset=plate_thickness)
    .circle(mid_groove_outer_radius)
    .circle(mid_groove_inner_radius)
    .cutBlind(-mid_groove_depth)
    .faces("<Z")
    .workplane()
    .circle(relief_pocket_radius)
    .cutBlind(-relief_pocket_depth)
    .workplane(offset=plate_thickness)
    .polarArray(mounting_radius, 0, 360, mounting_hole_count)
    .hole(mounting_hole_diameter)
    .faces(">Z")
    .workplane()
    .circle(boss_radius)
    .extrude(boss_height)
    .edges("|Z")
    .chamfer(edge_chamfer, edge_chamfer)
)
