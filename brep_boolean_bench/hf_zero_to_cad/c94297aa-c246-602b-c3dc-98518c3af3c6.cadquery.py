import cadquery as cq

plate_width = 80.0
plate_height = 60.0
plate_thickness = 6.0
hole_clearance_diameter = 10.0
hole_spacing = 30.0
hole_count = 3
gusset_height = 40.0
gusset_length = 25.0
gusset_thickness = 4.0
rib_width = 20.0
rib_height = 3.0
fillet_radius = 0.5
chamfer_distance = 2.0

# Base plate
plate = (
    cq.Workplane("XY")
    .rect(plate_width, plate_height)
    .extrude(plate_thickness)
)

# Clearance holes
plate = (
    plate.faces(">Z")
    .workplane()
    .rarray(hole_spacing, 0, hole_count, 1, center=True)
    .hole(hole_clearance_diameter)
)

# Reinforcement rib on top surface
rib = (
    plate.faces(">Z")
    .workplane(centerOption='CenterOfBoundBox')
    .rect(rib_width, rib_width)
    .extrude(rib_height)
)
plate = plate.union(rib)

# Side gusset attached to +Y face
gusset = (
    plate.faces(">Y")
    .workplane(centerOption='CenterOfBoundBox')
    .rect(gusset_thickness, gusset_height)
    .extrude(gusset_length)
)

# Combine plate and gusset
result = plate.union(gusset)

# Fillet on gusset base edges (vertical edges at +Y side)
result = result.edges(">Y and |Z").fillet(fillet_radius)

# 45° chamfer on outer side (+X face)
result = result.edges(">X").chamfer(chamfer_distance)
