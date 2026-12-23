import cadquery as cq

plate_length = 80
plate_width = 60
plate_thickness = 5
rib_height = 3
rib_width = 10
hole_diameter = 4
hole_spacing_x = 15
hole_spacing_y = 20
hole_rows = 3
hole_cols = 4
stagger_offset = 5
edge_chamfer = 1

# Base plate
base = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

# Peripheral rib raised around the perimeter
rib = (
    cq.Workplane("XY")
    .rect(plate_length + 2 * rib_width, plate_width + 2 * rib_width)
    .extrude(rib_height)
    .translate((0, 0, plate_thickness))
)

combined = base.union(rib)

# Generate staggered hole centers inside the inner plate area (excluding rib)
hole_points = []
inner_x_min = -plate_length/2 + rib_width
inner_x_max = plate_length/2 - rib_width
inner_y_min = -plate_width/2 + rib_width
inner_y_max = plate_width/2 - rib_width
for row in range(hole_rows):
    y = inner_y_min + (row + 0.5) * hole_spacing_y
    offset = stagger_offset if row % 2 else 0
    for col in range(hole_cols):
        x = inner_x_min + offset + (col + 0.5) * hole_spacing_x
        if x < inner_x_max and y < inner_y_max:
            hole_points.append((x, y))

vented = (
    combined
    .faces(">Z")
    .workplane()
    .pushPoints(hole_points)
    .hole(hole_diameter)
)

result = (
    vented
    .edges()
    .chamfer(edge_chamfer)
)
