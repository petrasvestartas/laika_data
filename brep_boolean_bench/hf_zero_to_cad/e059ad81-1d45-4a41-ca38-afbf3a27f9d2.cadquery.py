import cadquery as cq

# Parameters
plate_length = 80.0
plate_width = 40.0
plate_thickness = 6.0
rib_width = 20.0
rib_length_factor = 0.6
rib_length = plate_length * rib_length_factor
rib_height = 12.0
gusset_side = 30.0
gusset_thickness = plate_thickness
hole_diameter = 5.0
hole_spacing = 12.0
hole_count = 5
chamfer_distance = 0.8

# Base plate with auxiliary tab to create a composite sketch and initial chamfer on vertical edges
base = (
    cq.Workplane("XY")
    .sketch()
    .rect(plate_length, plate_width)
    .push([(plate_length/2 - 10, 0)])
    .rect(20, 10)
    .finalize()
    .extrude(plate_thickness)
    .edges("|Z")
    .chamfer(chamfer_distance)
)

# Stiffening rib on top surface, centered
rib = (
    base.faces(">Z").workplane()
    .center(0, 0)
    .rect(rib_width, rib_length)
    .extrude(rib_height)
)

# Triangular side gusset on the +Y face of the rib assembly
gusset = (
    rib.faces(">Y").workplane()
    .center(0, 0)
    .polygon(3, gusset_side/2)
    .extrude(gusset_thickness)
)

# Through‑hole pattern of five holes centered on the top face
hole_positions = [((i - (hole_count-1)/2) * hole_spacing, 0) for i in range(hole_count)]
result = (
    gusset.faces(">Z").workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)
