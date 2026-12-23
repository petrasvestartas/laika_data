import cadquery as cq

outer_diameter = 80
wall_thickness = 4
length = 60
cable_hole_diameter = 12
groove_radius = 1.5
groove_pitch = 6
groove_clearance = 2
chamfer_distance = 1.5

tab_thickness = 6
tab_height = 30
tab_width = 6

outer_radius = outer_diameter / 2.0
inner_radius = outer_radius - wall_thickness

base = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(length)
)

shell = base.shell(-wall_thickness)

through_hole = shell.faces(">Z").workplane().hole(cable_hole_diameter)

helix_height = length - 2 * chamfer_distance
helix = cq.Wire.makeHelix(
    pitch=groove_pitch,
    height=helix_height,
    radius=inner_radius - groove_clearance,
    center=(0, 0, chamfer_distance),
)

groove_profile = cq.Workplane("XY").circle(groove_radius)
groove = groove_profile.sweep(path=helix)

with_groove = through_hole.cut(groove)

# Mounting tab intersecting the outer wall, with chamfer applied before union
tab = (
    cq.Workplane("XZ")
    .center(outer_radius - tab_thickness / 2.0, length / 2.0)
    .rect(tab_thickness, tab_height)
    .extrude(tab_width)
)

tab_chamfered = tab.edges().chamfer(chamfer_distance)

part_with_tab = with_groove.union(tab_chamfered)

result = part_with_tab
