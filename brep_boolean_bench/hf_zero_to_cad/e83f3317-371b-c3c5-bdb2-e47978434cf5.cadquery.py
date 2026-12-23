import cadquery as cq

# Parameters (max dimension 100 units)
base_length = 80.0
base_width = 50.0
base_thickness = 6.0
plate_length = 70.0
plate_width = 40.0
plate_thickness = 4.0
mount_hole_dia = 5.0
mount_hole_spacing = 30.0
rib_width = 6.0
rib_height = 3.0
fillet_radius = 1.0
chamfer_distance = 0.5

# Base block
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Reinforcing plate centered on base
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
    .translate((0, 0, base_thickness))
)

# Add a rib that spans the full width of the plate
rib = (
    cq.Workplane("XY")
    .rect(rib_width, plate_width)
    .extrude(rib_height)
    .translate((0, 0, base_thickness + plate_thickness))
)

# Assemble components
assembly = base.union(plate).union(rib)

# Through hole array on top surface of plate (including rib height)
hole_depth = base_thickness + plate_thickness + rib_height
hole_positions = [(-mount_hole_spacing/2, 0), (mount_hole_spacing/2, 0)]
assembly = (
    assembly.faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(mount_hole_dia, depth=hole_depth)
)

# Fillet top edges of the reinforcing plate (edges on the highest Z face)
assembly = assembly.faces(">Z").edges().fillet(fillet_radius)

# Chamfer bottom edges of the base for safety
assembly = assembly.faces("<Z").edges().chamfer(chamfer_distance)

# Split the part along the YZ plane (X=0) to create a splitted component
split_parts = assembly.split(cq.Plane.YZ)

result = split_parts
