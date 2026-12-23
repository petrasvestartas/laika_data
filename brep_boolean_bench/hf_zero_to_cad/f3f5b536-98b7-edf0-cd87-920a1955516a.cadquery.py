import cadquery as cq
import math

knob_outer_radius = 20.0
knob_height = 30.0
shaft_radius = 6.0
shaft_height = 15.0
rib_height = 5.0
pot_cavity_radius = 8.0
pot_cavity_depth = 12.0
pin_hole_radius = 1.5
pin_spacing_deg = 30
pin_offset_from_center = pot_cavity_radius - 2.0
chamfer_size = 0.8

profile = (
    cq.Workplane("XZ")
    .moveTo(shaft_radius, 0)
    .lineTo(shaft_radius, shaft_height)
    .lineTo(knob_outer_radius, shaft_height + rib_height)
    .lineTo(knob_outer_radius, knob_height)
    .lineTo(0, knob_height)
    .lineTo(0, 0)
    .close()
    .revolve()
)

# Chamfer top outer edge for safety
profile = profile.faces(">Z").edges().chamfer(chamfer_size)

pin_positions = [
    (
        pin_offset_from_center * math.cos(math.radians(angle)),
        pin_offset_from_center * math.sin(math.radians(angle))
    )
    for angle in range(0, 360, pin_spacing_deg)
]

result = (
    profile
    .faces(">Z")
    .workplane()
    .pushPoints(pin_positions)
    .hole(pin_hole_radius)
)

cavity = (
    cq.Workplane("XY")
    .circle(pot_cavity_radius)
    .extrude(pot_cavity_depth)
)

result = result.cut(cavity)
