import cadquery as cq

# Parameters
plate_length = 100.0
plate_width = 80.0
plate_thickness = 5.0
shoulder_width = 30.0
shoulder_height = 8.0
central_hole_diameter = 20.0
corner_chamfer = 2.0
mounting_hole_diameter = 5.0
mounting_hole_offset = 15.0
rib_width = 10.0
rib_height = 3.0
rib_spacing = 20.0
pocket_depth = 2.0
pocket_margin = 10.0

# Base plate sketch (composite rectangle)
base_sketch = (
    cq.Sketch()
    .rect(plate_length, plate_width)
)

# Base plate extrusion using the sketch
base_plate = (
    cq.Workplane("XY")
    .add(base_sketch)
    .extrude(plate_thickness)
)

# Stepped shoulder solid (rectangular block) positioned on -X edge
shoulder = (
    cq.Workplane("XY")
    .add(cq.Sketch().rect(shoulder_width, plate_width))
    .extrude(shoulder_height)
    .translate((-plate_length/2 - shoulder_width/2, 0, 0))
)

# Union base plate and shoulder
result = base_plate.union(shoulder)

# Central through hole
result = (
    result
    .faces(">Z")
    .workplane()
    .hole(central_hole_diameter)
)

# Chamfer outer vertical edges (corner chamfer)
result = result.edges("|Z").chamfer(corner_chamfer)

# Mounting holes pattern (two holes symmetric about centre)
mounting_points = [(-plate_length/2 + mounting_hole_offset, 0),
                   ( plate_length/2 - mounting_hole_offset, 0)]
result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints(mounting_points)
    .hole(mounting_hole_diameter)
)

# Top ribs: rectangular ribs spanning most of the width, spaced along length
rib = (
    cq.Workplane("XY")
    .rect(rib_width, plate_width - 2*rib_spacing)
    .extrude(rib_height)
)

rib_count = int((plate_length - 2*mounting_hole_offset) // (rib_width + rib_spacing))

for i in range(rib_count):
    x_pos = -plate_length/2 + mounting_hole_offset + i*(rib_width + rib_spacing) + rib_width/2
    rib_instance = rib.translate((x_pos, 0, plate_thickness))
    result = result.union(rib_instance)

# Backside pocket for weight reduction (central rectangular pocket)
pocket_width = plate_width - 2*pocket_margin
pocket_length = plate_length - 2*pocket_margin
pocket = (
    cq.Workplane("XY", origin=(0, 0, -plate_thickness))
    .sketch()
    .rect(pocket_length, pocket_width)
    .finalize()
    .extrude(pocket_depth)
)
result = result.cut(pocket)
