import cadquery as cq
from types import SimpleNamespace as Measures

params = Measures(
    outer_diameter = 40.0,
    total_height = 20.0,
    boss_diameter = 15.0,
    rib_thickness = 5.0,
    rib_height = 4.0,
    rib_start_z = 6.0,
    base_fillet_radius = 1.0
)

outer_radius = params.outer_diameter / 2.0
boss_radius = params.boss_diameter / 2.0
rib_outer_radius = outer_radius
rib_inner_radius = outer_radius - params.rib_thickness

profile = (
    cq.Workplane('XZ')
    .moveTo(rib_outer_radius, 0)
    .lineTo(rib_outer_radius, params.rib_start_z)
    .lineTo(rib_inner_radius, params.rib_start_z)
    .lineTo(rib_inner_radius, params.rib_start_z + params.rib_height)
    .lineTo(rib_outer_radius, params.rib_start_z + params.rib_height)
    .lineTo(rib_outer_radius, params.total_height)
    .lineTo(boss_radius, params.total_height)
    .lineTo(boss_radius, 0)
    .lineTo(0, 0)
    .close()
)

result = (
    profile
    .revolve()
    .faces('<Z')
    .edges()
    .fillet(params.base_fillet_radius)
)
