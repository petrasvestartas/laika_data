import cadquery as cq

outer_radius = 40
height = 60
wall_thickness = 5
inner_radius = outer_radius - wall_thickness
notch_width = 4
notch_height = 10
boss_radius = 8
boss_height = 30
boss_base_elev = 5
chamfer_dist = 2
mount_hole_dia = 8
mount_hole_offset = outer_radius - wall_thickness/2

outer_profile = (
    cq.Workplane("XZ")
    .moveTo(outer_radius, 0)
    .lineTo(outer_radius, height)
    .lineTo(outer_radius, height - notch_height)
    .lineTo(outer_radius - notch_width, height - notch_height)
    .lineTo(outer_radius - notch_width, notch_height)
    .lineTo(outer_radius, notch_height)
    .close()
    .revolve()
)

inner_cavity = (
    cq.Workplane("XY")
    .circle(inner_radius)
    .extrude(height)
)

base = outer_profile.cut(inner_cavity)

boss_offset = inner_radius - boss_radius / 2

boss = (
    cq.Workplane("XY")
    .center(boss_offset, 0)
    .circle(boss_radius)
    .extrude(boss_height)
    .translate((0, 0, boss_base_elev))
)

with_boss = base.union(boss)

with_holes = (
    with_boss.faces(">Z").workplane()
    .pushPoints([ (mount_hole_offset, 0), (-mount_hole_offset, 0) ])
    .hole(mount_hole_dia)
)

chamfered = with_holes.edges("|Z").chamfer(chamfer_dist)

result = chamfered
