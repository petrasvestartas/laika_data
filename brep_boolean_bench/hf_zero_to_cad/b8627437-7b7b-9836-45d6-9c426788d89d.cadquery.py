import cadquery as cq

# Parameters
overall_length = 80.0
overall_width = 40.0
overall_thickness = 10.0

tab_length = 30.0
tab_width = 20.0

clearance_hole_diameter = 6.0
clearance_hole_offset_from_front = 12.0

mount_hole_diameter = 4.0
mount_hole_edge_gap = 5.0

chamfer_distance = 1.0

rib_width = 5.0
rib_height = 2.0
rib_offset_from_center = 10.0

# Base block
base = (
    cq.Workplane("XY")
    .box(overall_length, overall_width, overall_thickness, centered=True)
)

# Pull tab (added on positive X side)
# Position the workplane at the top face of the base, offset to where the tab will be created
tab_wp_origin = (
    overall_length / 2 - tab_length / 2,
    0,
    overall_thickness / 2,
)

tab = (
    cq.Workplane("XY", origin=tab_wp_origin)
    .rect(tab_length, tab_width)
    .extrude(overall_thickness)
)

# Union base and tab
core_pull = base.union(tab)

# Chamfer outer edges for mold release (applied before adding ribs)
core_pull = core_pull.edges().chamfer(chamfer_distance)

# Bottom ribs for added stiffness (mirrored on both sides of the center line)
ribs = (
    core_pull
    .faces("<Z")
    .workplane()
    .pushPoints([(0, rib_offset_from_center), (0, -rib_offset_from_center)])
    .rect(overall_length - 20, rib_width)
    .extrude(rib_height)
)
core_pull = core_pull.union(ribs)

# Clearance hole through the tab (actuator attachment)
hole_x = overall_length / 2 - clearance_hole_offset_from_front
hole_y = 0.0
core_pull = (
    core_pull
    .faces(">Z")
    .workplane()
    .center(hole_x, hole_y)
    .hole(clearance_hole_diameter)
)

# Mounting holes in four corners of the base
corner_x = overall_length / 2 - mount_hole_edge_gap - mount_hole_diameter / 2
corner_y = overall_width / 2 - mount_hole_edge_gap - mount_hole_diameter / 2
core_pull = (
    core_pull
    .faces("<Z")
    .workplane()
    .pushPoints([
        (corner_x, corner_y),
        (-corner_x, corner_y),
        (-corner_x, -corner_y),
        (corner_x, -corner_y),
    ])
    .hole(mount_hole_diameter)
)

result = core_pull