import cadquery as cq

# parameters
outer_diameter = 80.0
thickness = 20.0
pilot_hole_diameter = 5.0
groove_width = 4.0
groove_depth = 3.0
tapped_hole_diameter = 6.0
tapped_hole_depth = thickness/2
fillet_radius = 1.0

# derived dimensions
outer_radius = outer_diameter / 2.0
pilot_radius = pilot_hole_diameter / 2.0
groove_outer_radius = pilot_radius + groove_depth

# base disc
part = (
    cq.Workplane("XY")
    .cylinder(height=thickness, radius=outer_radius)
)

# central pilot hole through entire thickness
part = part.workplane().hole(pilot_hole_diameter)

# groove cutter: a thin cylindrical shell around pilot hole
groove_cutter = (
    cq.Workplane("XY")
    .cylinder(height=groove_width, radius=groove_outer_radius)
    .faces(">Z")
    .workplane()
    .hole(pilot_hole_diameter)
    .translate((0, 0, (thickness - groove_width) / 2))
)

part = part.cut(groove_cutter)

# tapped holes arranged on a circular pattern
tap_radius = (outer_radius + pilot_radius) / 2.0
part = (
    part.faces(">Z")
    .workplane()
    .polarArray(radius=tap_radius, startAngle=0, count=4, angle=360)
    .hole(tapped_hole_diameter, depth=tapped_hole_depth)
)

# fillet outer perimeter edges for safety
part = part.edges().fillet(fillet_radius)

result = part