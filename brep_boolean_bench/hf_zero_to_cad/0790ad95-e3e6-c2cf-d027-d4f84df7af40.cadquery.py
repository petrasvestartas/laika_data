import cadquery as cq

# Parameters
outer_diameter = 80.0
wall_thickness = 6.0
length = 60.0
inner_diameter = outer_diameter - 2 * wall_thickness
hole_diameter = 12.0
hole_count = 6
fillet_radius = 1.5
flange_thickness = 10.0
rib_thickness = 3.0
rib_width = 12.0
rib_spacing = 15.0

# Base cylinder shell with filleted top/bottom edges
outer_cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(length)
inner_cyl = cq.Workplane("XY").circle(inner_diameter / 2).extrude(length)
base_shell = outer_cyl.cut(inner_cyl)
base_shell = base_shell.edges("<Z").fillet(fillet_radius)
# Add flange at one end (extra thickness on outer face)
flange = (
    cq.Workplane("XY")
    .center(0, length / 2 - flange_thickness / 2)
    .circle(outer_diameter / 2)
    .extrude(flange_thickness)
)
# Combine shell and flange
housing = base_shell.union(flange)
# Add internal transverse ribs for stiffness
rib_assembly = cq.Workplane("XY")
num_ribs = int((length - flange_thickness) // rib_spacing)
for i in range(num_ribs):
    z_pos = -length / 2 + flange_thickness + rib_spacing * (i + 1)
    rib = (
        cq.Workplane("XY")
        .center(0, z_pos)
        .rect(rib_width, wall_thickness)
        .extrude(rib_thickness)
        .translate((inner_diameter / 2, 0, 0))
    )
    rib_assembly = rib_assembly.union(rib)

housing = housing.union(rib_assembly)
# Through holes for balance weight (radial holes through wall)
hole_center_radius = (inner_diameter / 2 + outer_diameter / 2) / 2
hole_depth = wall_thickness + 1.0
hole_profile = (
    cq.Workplane("XY")
    .center(hole_center_radius, 0)
    .circle(hole_diameter / 2)
    .extrude(hole_depth)
)
# Create polar array of holes
hole_array = cq.Workplane("XY")
for i in range(hole_count):
    angle = 360.0 / hole_count * i
    hole = hole_profile.rotate((0, 0, 0), (0, 0, 1), angle)
    hole_array = hole_array.union(hole)

result = housing.cut(hole_array)
