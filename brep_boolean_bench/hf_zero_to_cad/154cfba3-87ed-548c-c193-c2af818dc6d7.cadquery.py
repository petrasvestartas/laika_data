import cadquery as cq
from types import SimpleNamespace as Measures

# Parameters
m = Measures(
    chord_length=60.0,
    block_thickness=12.0,
    block_height=18.0,
    arc_outer_diameter=100.0,
    top_fillet_radius=2.5,
    side_fillet_radius=2.0,
    chamfer_distance=0.8,
    boss_diameter=20.0,
    boss_height=10.0,
    hole_diameter=6.0,
    hole_grid_spacing=30.0
)

# Derived dimensions
m.arc_outer_radius = 0.5 * m.arc_outer_diameter
m.arc_center_diameter = m.arc_outer_diameter - m.block_thickness
m.arc_center_radius = 0.5 * m.arc_center_diameter
m.arc_center_angle = __import__('math').degrees(
    __import__('math').acos(
        (2 * m.arc_center_radius**2 - m.chord_length**2) / (2 * m.arc_center_radius**2)
    )
)
m.arc_secant_angle = 0.5 * (180.0 - m.arc_center_angle)

# Create arced path for sweep
arc_path = (
    cq.Workplane('XY')
    .radiusArc((m.chord_length, 0.0), m.arc_center_radius)
    .wire()
)

# Sweep rectangular cross‑section along the path to form the block
base_block = (
    cq.Workplane('XY')
    .transformed(rotate=(90, -m.arc_secant_angle, 0))
    .rect(m.block_thickness, m.block_height)
    .sweep(arc_path, transition='round')
    .edges('|Z')
    .fillet(m.side_fillet_radius)
    .edges('>Z')
    .fillet(m.top_fillet_radius)
    .edges('<Z')
    .chamfer(m.chamfer_distance)
)

# Add central cylindrical boss on the top face
with_boss = (
    base_block
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .circle(m.boss_diameter / 2.0)
    .extrude(m.boss_height)
)

# Pattern of four through holes on the top face, centered around the boss
result = (
    with_boss
    .faces('>Z')
    .workplane()
    .rarray(m.hole_grid_spacing, m.hole_grid_spacing, 2, 2)
    .hole(m.hole_diameter)
)
