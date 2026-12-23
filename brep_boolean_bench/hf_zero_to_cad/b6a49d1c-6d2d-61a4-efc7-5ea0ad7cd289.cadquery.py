import cadquery as cq

bracket_length = 80.0
bracket_width = 40.0
bracket_thickness = 6.0
rib_height = 8.0
rib_width = 6.0
rib_spacing = 12.0
rib_count = 3
rib_length = bracket_length - 10.0
edge_clearance = 5.0
diamond_width = 4.0
diamond_height = 2.0
diamond_depth = 1.0
clearance_hole_dia = 5.0
clearance_hole_offset_x = 0.0
clearance_hole_offset_y = 0.0
chamfer_size = 0.5

# Base plate
base = (
    cq.Workplane("XY")
    .rect(bracket_length, bracket_width)
    .extrude(bracket_thickness)
)

# Compute rib Y offsets (symmetrical)
rib_offsets = []
start = -((rib_count - 1) * rib_spacing) / 2.0
for i in range(rib_count):
    rib_offsets.append(start + i * rib_spacing)

central_index = rib_count // 2
central_y = rib_offsets[central_index]
other_offsets = [y for i, y in enumerate(rib_offsets) if i != central_index]

# Other ribs
if other_offsets:
    other_ribs = (
        cq.Workplane("XY")
        .workplane(offset=bracket_thickness)
        .pushPoints([(0, y) for y in other_offsets])
        .rect(rib_length, rib_width)
        .extrude(rib_height)
    )
else:
    other_ribs = cq.Workplane("XY")

# Central rib before pattern
central_rib = (
    cq.Workplane("XY")
    .workplane(offset=bracket_thickness)
    .center(0, central_y)
    .rect(rib_length, rib_width)
    .extrude(rib_height)
)

# Diamond pattern cut on central rib top face
num_diamonds = int((rib_length - 2 * edge_clearance) // (diamond_width * 1.5))
if num_diamonds < 2:
    num_diamonds = 2
spacing = (rib_length - 2 * edge_clearance) / (num_diamonds - 1)
pattern_pts = []
for i in range(num_diamonds):
    x = -rib_length / 2 + edge_clearance + i * spacing
    pattern_pts.append((x, 0))

central_rib = (
    central_rib
    .faces(">Z")
    .workplane()
    .pushPoints(pattern_pts)
    .polygon(4, diamond_width)
    .rotate((0, 0, 0), (0, 0, 1), 45)
    .cutBlind(-diamond_depth)
)

# Assemble all parts
result = base.union(other_ribs).union(central_rib)

# Clearance hole through entire part
result = (
    result
    .faces("<Z")
    .workplane()
    .center(clearance_hole_offset_x, clearance_hole_offset_y)
    .hole(clearance_hole_dia)
)

# Chamfer outer edges parallel to Z
result = result.edges("|Z").chamfer(chamfer_size)
