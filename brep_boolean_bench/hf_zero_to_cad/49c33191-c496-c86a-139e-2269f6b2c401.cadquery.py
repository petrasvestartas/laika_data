import cadquery as cq

plate_length = 100.0
plate_width = 80.0
plate_thickness = 5.0
wall_thickness = 2.0
rib_width = 12.0
rib_height = 3.0
rib_offset = 0.0
hole_diameter = 4.0
hole_rows = 2
hole_columns = 5
hole_edge_clearance = 6.0
hole_spacing_x = (plate_length - 2 * hole_edge_clearance) / (hole_columns - 1)
hole_spacing_y = (plate_width - 2 * hole_edge_clearance) / (hole_rows - 1)
chamfer_distance = 0.8

# base plate solid
base = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

# internal rib on inner side
rib = (
    base.faces("<Z")
    .workplane(invert=True)
    .center(0, 0)
    .rect(rib_width, plate_length)
    .extrude(rib_height)
)

combined = base.union(rib)

# generate hole positions
points = []
for i in range(hole_columns):
    x = -plate_length / 2 + hole_edge_clearance + i * hole_spacing_x
    for j in range(hole_rows):
        y = -plate_width / 2 + hole_edge_clearance + j * hole_spacing_y
        points.append((x, y))

# drill holes through the plate
drilled = (
    combined.faces(">Z")
    .workplane()
    .pushPoints(points)
    .hole(hole_diameter)
)

# chamfer outer edges
result = drilled.edges("|Z").chamfer(chamfer_distance)
