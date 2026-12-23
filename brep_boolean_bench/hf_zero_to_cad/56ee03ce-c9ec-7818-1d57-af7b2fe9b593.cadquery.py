import cadquery as cq
import math

# Core dimensions (max 100 units ≈ 10 cm)
base_radius = 30.0               # gear body radius
base_height = 12.0               # body thickness
rim_thickness = 8.0              # radial extension for crowned rim
rim_height = 6.0                 # rim axial height
central_hole_dia = 6.0           # central clearance
number_of_teeth = 20
chamfer_size = 0.8               # edge break for safety

# Derived values
outer_radius = base_radius + rim_thickness
pitch_angle = 2 * math.pi / number_of_teeth
# Tooth dimensions (60 % of pitch width, 80 % of rim thickness)
tooth_width = 0.6 * pitch_angle * outer_radius
tooth_radial_depth = 0.8 * rim_thickness

# Base cylinder
base = (
    cq.Workplane("XY")
    .circle(base_radius)
    .extrude(base_height)
)

# Crown rim as annular extrusion
rim = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .circle(base_radius)  # creates annulus
    .extrude(rim_height)
)

# Combine body and rim
gear_body = base.union(rim)

# Central clearance hole through full thickness
gear_body = (
    gear_body.faces(">Z")
    .workplane()
    .hole(central_hole_dia)
)

# Single tooth solid (rectangle extruded through whole part)
raw_tooth = (
    cq.Workplane("XY")
    .rect(tooth_width, tooth_radial_depth)
    .extrude(- (rim_height + base_height + 1))
)
# Translate tooth outward so its inner face sits near the base radius
base_tooth = raw_tooth.translate((base_radius + tooth_radial_depth / 2, 0, 0))

# Build full set of teeth by rotating the base tooth
teeth = base_tooth
for i in range(1, number_of_teeth):
    angle = i * 360.0 / number_of_teeth
    teeth = teeth.union(base_tooth.rotate((0, 0, 0), (0, 0, 1), angle))

# Subtract teeth from gear body
gear_with_teeth = gear_body.cut(teeth)

# Small central raised feature (illustrative crown hub)
central_crown = (
    cq.Workplane("XY")
    .circle(base_radius * 0.3)
    .extrude(rim_height * 0.5)
)

# Assemble final part and add chamfers on all edges for safety
result = (
    gear_with_teeth.union(central_crown)
    .edges()
    .chamfer(chamfer_size)
)
