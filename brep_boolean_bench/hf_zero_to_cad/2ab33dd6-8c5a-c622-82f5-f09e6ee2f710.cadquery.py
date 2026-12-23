import cadquery as cq

outer_diameter = 80.0
inner_diameter = 60.0
height = 40.0
rib_height = 5.0
rib_start_ratio = 0.25
rib_end_ratio = 0.75
fillet_radius = 2.0
hole_diameter = 12.0
boss_diameter = 20.0
boss_height = 30.0
tab_diameter = 10.0
tab_height = 6.0

outer_radius = outer_diameter / 2.0
inner_radius = inner_diameter / 2.0
rib_start_height = height * rib_start_ratio
rib_end_height = height * rib_end_ratio
wall_thickness = (outer_diameter - inner_diameter) / 2.0

profile = (
    cq.Workplane("XY")
    .moveTo(inner_radius, 0)
    .lineTo(inner_radius, height)
    .lineTo(outer_radius, height)
    .lineTo(outer_radius, rib_end_height)
    .lineTo(outer_radius + rib_height, rib_end_height)
    .lineTo(outer_radius + rib_height, rib_start_height)
    .lineTo(outer_radius, rib_start_height)
    .lineTo(outer_radius, 0)
    .close()
)

base = profile.revolve()

inner_boss = (
    cq.Workplane("XZ")
    .center(inner_radius - wall_thickness / 2.0, height / 2.0)
    .circle(boss_diameter / 2.0)
    .extrude(boss_height)
)

with_boss = base.union(inner_boss)

tabs = (
    with_boss.faces("|Z").workplane()
    .polarArray(radius=outer_radius, startAngle=0, count=2, angle=180)
    .circle(tab_diameter / 2.0)
    .extrude(tab_height)
)

processed = tabs.edges("|Z").fillet(fillet_radius)

result = processed.hole(hole_diameter)
