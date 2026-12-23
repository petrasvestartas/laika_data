import cadquery as cq
from types import SimpleNamespace as Measures

# Parameters for Z spacer
m = Measures(
    outer_diameter = 60.0,          # overall outer diameter (max 100 units)
    spacer_height = 15.0,          # height of the main spacer body
    central_hole_diameter = 20.0,  # through-hole diameter
    bottom_fillet_radius = 2.0,    # radius of bottom fillet
    rib_outer_diameter = 68.0,     # outer diameter of the annular rib (slightly larger than body)
    rib_inner_diameter = 52.0,     # inner diameter of the rib (defines rib width)
    rib_height = 4.0               # height of the rib above the top surface
)

# Derived radii
outer_radius = m.outer_diameter / 2.0
central_hole_radius = m.central_hole_diameter / 2.0
rib_outer_radius = m.rib_outer_diameter / 2.0
rib_inner_radius = m.rib_inner_diameter / 2.0

# Base spacer body
base = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(m.spacer_height)
    # bottom fillet on the outer edge where the bottom face meets the side wall
    .faces("<Z")
    .edges()
    .fillet(m.bottom_fillet_radius)
    # central through‑hole
    .hole(m.central_hole_diameter)
)

# Annular rib placed on top of the spacer
rib = (
    cq.Workplane("XY")
    .workplane(offset=m.spacer_height)
    .circle(rib_outer_radius)
    .circle(rib_inner_radius)
    .extrude(m.rib_height)
)

result = base.union(rib)
