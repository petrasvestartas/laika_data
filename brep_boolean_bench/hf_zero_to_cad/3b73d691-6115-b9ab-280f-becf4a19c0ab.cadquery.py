import cadquery as cq

# Parameters
arm_length = 80.0
arm_width = 20.0
arm_thickness = 10.0
boss_diameter = 20.0
boss_length = 30.0
double_fillet_small = 0.5
double_fillet_large = 1.5
blind_hole_diameter = 5.0
blind_hole_depth = 6.0
hole_offset_along = 40.0
rib_width = 4.0
rib_length = 12.0
rib_height = 5.0

base = cq.Workplane("XY").rect(arm_length, arm_width).extrude(arm_thickness)

# Apply small fillet on vertical edges (Z direction)
arm = base.edges("|Z").fillet(double_fillet_small)
# Apply larger fillet on horizontal edges (X direction)
arm = arm.edges("|X").fillet(double_fillet_large)

boss = (
    cq.Workplane("YZ")
    .circle(boss_diameter / 2)
    .extrude(boss_length)
    .translate((arm_length / 2 - boss_length / 2, 0, arm_thickness / 2))
)

assembly = arm.union(boss)

assembly = (
    assembly.faces(">Z")
    .workplane()
    .center(-arm_length / 2 + hole_offset_along, 0)
    .hole(blind_hole_diameter, blind_hole_depth)
)

for offset in (-arm_width / 4, arm_width / 4):
    assembly = (
        assembly.faces(">Z")
        .workplane()
        .center(0, offset)
        .rect(rib_width, rib_length)
        .extrude(rib_height)
    )

result = assembly