import cadquery as cq

# Parameters
plate_length = 80.0
plate_width = 60.0
plate_thickness = 5.0
shoulder_extra_height = 3.0
shoulder_length = 20.0
chamfer_size = 0.5
hole_diameter = 4.0
counterbore_diameter = 7.0
counterbore_depth = 3.0
edge_margin = 10.0
hole_count = 5
rib_thickness = 4.0
rib_width = 6.0
rib_offset = 15.0

# Base plate
base = cq.Workplane("XY").rect(plate_width, plate_length).extrude(plate_thickness)

# Stepped shoulder on +Y side
shoulder = (
    base.faces(">Z").workplane()
        .center(0, (plate_length/2) - (shoulder_length/2))
        .rect(plate_width, shoulder_length)
        .extrude(shoulder_extra_height)
)

# Add ribs on bottom side for stiffness
rib_face = base.faces("<Z").workplane()
rib1 = (
    rib_face.center(-plate_width/2 + rib_offset, 0)
        .rect(rib_width, rib_thickness)
        .extrude(plate_thickness)
)
rib2 = (
    rib_face.center(plate_width/2 - rib_offset, 0)
        .rect(rib_width, rib_thickness)
        .extrude(plate_thickness)
)

# Combine base, shoulder, ribs
combined = base.union(shoulder).union(rib1).union(rib2)

# Counterbored holes pattern (centered in width)
spacing = (plate_length - 2*edge_margin) / (hole_count - 1)
points = [(0, edge_margin + i*spacing) for i in range(hole_count)]

holes = (
    combined.faces(">Z").workplane()
        .pushPoints(points)
        .cboreHole(hole_diameter, counterbore_diameter, counterbore_depth)
)

# Chamfer outer edges for safety
result = (
    holes.edges("|Z")
        .chamfer(chamfer_size)
)
