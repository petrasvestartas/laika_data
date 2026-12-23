import cadquery as cq
import math
base_diameter = 80.0
base_radius = base_diameter / 2.0
base_height = 20.0
hex_outer_diameter = 70.0
hex_frame_thickness = 4.0
hex_inner_diameter = hex_outer_diameter - 2.0 * hex_frame_thickness
hex_height = 8.0
boss_radius = 10.0
boss_height = 5.0
countersink_hole_diameter = 5.0
countersink_diameter = 9.0
countersink_angle = 82.0
shell_thickness = 2.5
hole_pattern_radius = 30.0
hole_count = 8
hole_positions = [(hole_pattern_radius * math.cos(math.radians(i * 360.0 / hole_count)),
                  hole_pattern_radius * math.sin(math.radians(i * 360.0 / hole_count)))
                 for i in range(hole_count)]
# Base cylinder via revolve
base = (
    cq.Workplane('XZ')
    .moveTo(0, 0)
    .lineTo(base_radius, 0)
    .lineTo(base_radius, base_height)
    .lineTo(0, base_height)
    .close()
    .revolve()
)
# Hexagonal frame as raised ring
hex_outer = (
    cq.Workplane('XY')
    .polygon(6, hex_outer_diameter)
    .extrude(hex_height)
)
hex_inner = (
    cq.Workplane('XY')
    .polygon(6, hex_inner_diameter)
    .extrude(hex_height)
)
hex_frame = hex_outer.cut(hex_inner)
# Central boss
boss = (
    cq.Workplane('XY')
    .circle(boss_radius)
    .extrude(boss_height)
)
# Combine base, frame, and boss
combined = base.union(hex_frame).union(boss)
# Apply uniform shell thickness
shelled = combined.shell(shell_thickness)
# Add countersunk mounting holes on top surface
result = (
    shelled
    .faces('>Z')
    .workplane()
    .pushPoints(hole_positions)
    .cskHole(countersink_hole_diameter, countersink_diameter, countersink_angle, base_height + hex_height + boss_height)
)
