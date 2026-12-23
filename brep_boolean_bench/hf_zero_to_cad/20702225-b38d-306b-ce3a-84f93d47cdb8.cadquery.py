import cadquery as cq

bracket_length = 80.0
bracket_width = 30.0
bracket_thickness = 8.0
edge_clearance = 5.0
hole_diameter = 6.0
chamfer_size = 2.0
rib_height = 4.0
rib_spacing_count = 2

# Base L-shaped bracket created from two rectangles
vertical_leg = (
    cq.Workplane("XY")
    .rect(bracket_width, bracket_length)
    .extrude(bracket_thickness)
)
horizontal_leg = (
    cq.Workplane("XY")
    .rect(bracket_width * 2, bracket_width)
    .extrude(bracket_thickness)
    .translate((0, bracket_length - bracket_width, 0))
)
base_l = vertical_leg.union(horizontal_leg)

# Reinforced triangular gusset merging into the inner corner
gusset = (
    cq.Workplane("XY")
    .polyline([
        (bracket_width, bracket_width),
        (bracket_width, bracket_length - bracket_width),
        (bracket_width * 2, bracket_width),
    ])
    .close()
    .extrude(bracket_thickness)
)
combined = base_l.union(gusset)

# Chamfer on inner concave corner edges
combined = combined.edges("((>X and <Y) or (<X and >Y))").chamfer(chamfer_size)

# Hole pattern on vertical leg
hole_x = edge_clearance
hole_y_positions = [edge_clearance, bracket_length / 2, bracket_length - edge_clearance]
points = [(hole_x, y) for y in hole_y_positions]
combined = combined.faces(">Z").workplane().pushPoints(points).hole(hole_diameter)

# Reinforcing ribs on back side of vertical leg
rib_count = rib_spacing_count
rib_spacing = (bracket_length - 2 * edge_clearance) / (rib_count + 1)
for i in range(rib_count):
    rib_center_y = edge_clearance + (i + 1) * rib_spacing
    rib = (
        cq.Workplane("XY")
        .center(bracket_width / 2, rib_center_y)
        .rect(bracket_width - 2 * edge_clearance, rib_height)
        .extrude(bracket_thickness)
    )
    combined = combined.union(rib)

result = combined