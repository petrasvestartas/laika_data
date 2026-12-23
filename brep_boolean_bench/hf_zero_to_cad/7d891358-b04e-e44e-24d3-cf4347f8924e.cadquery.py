import cadquery as cq

# Dimensions
outer_length = 80.0
outer_width = 50.0
outer_height = 30.0
wall_thickness = 2.0
lid_thickness = 4.0
rib_thickness = 3.0
rib_height = 8.0
rib_spacing = 20.0
socket_recess_length = 40.0
socket_recess_width = 30.0
socket_recess_depth = 6.0
snap_tab_thickness = 1.5
snap_tab_height = 3.0
chamfer_size = 0.5

# Base enclosure with lid
base = (
    cq.Workplane("XY")
    .box(outer_length, outer_width, outer_height + lid_thickness, centered=(True, True, False))
    .faces("<Z or >X or <X or >Y or <Y")
    .shell(-wall_thickness)
)

# Recessed socket area on interior top surface
socket = (
    base
    .faces(">Z[-2]")
    .workplane()
    .rect(socket_recess_length, socket_recess_width)
    .cutBlind(-socket_recess_depth)
)

# Internal ribs on interior bottom surface
ribs = (
    socket
    .faces("<Z")
    .workplane()
    .rarray(rib_spacing, 0, int((outer_length - 2 * wall_thickness) / rib_spacing) + 1, 1, center=True)
    .rect(rib_thickness, rib_thickness)
    .extrude(rib_height)
)

# Snap-over lid separate part
lid = (
    cq.Workplane("XY")
    .box(outer_length, outer_width, lid_thickness, centered=(True, True, False))
    .faces("<Z")
    .workplane()
    .rect(outer_length - 2 * snap_tab_thickness, outer_width - 2 * snap_tab_thickness)
    .cutBlind(-(lid_thickness - snap_tab_height))
)

# Assemble lid onto body
assembly = (
    ribs
    .union(lid.translate((0, 0, outer_height)))
    .edges("|Z")
    .chamfer(chamfer_size)
)

result = assembly