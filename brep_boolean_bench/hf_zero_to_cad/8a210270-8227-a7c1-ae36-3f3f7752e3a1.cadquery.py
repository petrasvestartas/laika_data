import cadquery as cq

plate_width = 100.0
plate_height = 80.0
plate_thickness = 5.0
cutout_size = 40.0
cutout_depth = 3.5
hole_diameter = 6.0
hole_spacing_x = 30.0
hole_spacing_y = 20.0
hole_rows = 2
hole_cols = 4
edge_chamfer = 0.8
rib_thickness = 3.0
rib_height = 2.0
mount_hole_dia = 8.0
mount_hole_offset = 10.0
extra_extrude = 2.0

# Base plate
base = (
    cq.Workplane("XY")
    .rect(plate_width, plate_height)
    .extrude(plate_thickness)
)

# Recessed square cutout centered on plate
cutout = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(cutout_size, cutout_size)
    .extrude(-cutout_depth)
)

# Reinforcement ribs forming a cross around the cutout
rib_vert = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(rib_thickness, cutout_size + 2 * rib_thickness)
    .extrude(rib_height)
)

rib_horiz = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(cutout_size + 2 * rib_thickness, rib_thickness)
    .extrude(rib_height)
)

rib = rib_vert.union(rib_horiz)

# Mounting holes solid (through cylinders)
mount_holes = (
    cq.Workplane("XY")
    .pushPoints([
        ( plate_width/2 - mount_hole_offset,  plate_height/2 - mount_hole_offset),
        (-plate_width/2 + mount_hole_offset,  plate_height/2 - mount_hole_offset),
        ( plate_width/2 - mount_hole_offset, -plate_height/2 + mount_hole_offset),
        (-plate_width/2 + mount_hole_offset, -plate_height/2 + mount_hole_offset),
    ])
    .circle(mount_hole_dia/2)
    .extrude(plate_thickness + extra_extrude)
)

# Grid of eight through holes (2 rows x 4 columns) solid cylinders
hole_grid = (
    cq.Workplane("XY")
    .center(-((hole_cols-1)*hole_spacing_x)/2, -((hole_rows-1)*hole_spacing_y)/2)
    .rarray(hole_spacing_x, hole_spacing_y, hole_cols, hole_rows)
    .circle(hole_diameter/2)
    .extrude(plate_thickness + extra_extrude)
)

result = (
    base
    .cut(cutout)
    .union(rib)
    .cut(mount_holes)
    .cut(hole_grid)
    .edges("|Z")
    .chamfer(edge_chamfer)
)
