import cadquery as cq
import math

# Parameters
outer_radius = 30.0
inner_radius = 15.0
vertical_leg = 50.0
horizontal_leg = 40.0
rib_width = 5.0
rib_length = 10.0
chamfer_size = 2.0
hole_diameter = 5.0
hole_spacing_angle_deg = 30.0

# Profile for L‑shape with rib on inner bend
profile = (
    cq.Workplane('XZ')
    .moveTo(0, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, vertical_leg)
    .lineTo(inner_radius, vertical_leg)
    # rib on inner bend
    .lineTo(inner_radius, vertical_leg + rib_length)
    .lineTo(inner_radius + rib_width, vertical_leg + rib_length)
    .lineTo(inner_radius + rib_width, vertical_leg)
    .lineTo(inner_radius, vertical_leg)
    # horizontal leg
    .lineTo(inner_radius, vertical_leg + horizontal_leg)
    .lineTo(0, vertical_leg + horizontal_leg)
    .close()
)

# Revolve profile around Z to create L‑bracket
bracket = profile.revolve(360)

# Simulated chamfer on outer corner using a cutting box
chamfer_cut = (
    cq.Workplane('XY')
    .box(chamfer_size * 2, outer_radius * 2, chamfer_size * 2)
    .translate((outer_radius - chamfer_size, vertical_leg + horizontal_leg - chamfer_size, 0))
)
bracket = bracket.cut(chamfer_cut)

# Create mounting holes on outer cylindrical surface of vertical leg
angle_rad = math.radians(hole_spacing_angle_deg)
positions = [
    (outer_radius * math.cos(angle_rad), outer_radius * math.sin(angle_rad)),
    (outer_radius * math.cos(-angle_rad), outer_radius * math.sin(-angle_rad))
]
holes = cq.Workplane('XY')
for pos in positions:
    holes = holes.union(
        cq.Workplane('XY')
        .circle(hole_diameter / 2)
        .extrude(outer_radius * 2)
        .translate((pos[0], pos[1], vertical_leg / 2))
    )
bracket = bracket.cut(holes)

result = bracket