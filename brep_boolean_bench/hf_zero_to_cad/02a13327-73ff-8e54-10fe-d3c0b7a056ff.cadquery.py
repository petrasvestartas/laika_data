import cadquery as cq

# Parameters
elbow_angle = 120
elbow_length = 30
outer_radius_start = 8
outer_radius_end = 6
wall_thickness = 1.5
pin_hole_diameter = 2.0
pin_hole_radius = pin_hole_diameter / 2.0
chamfer_size = 0.5
slot_width = 4.0
slot_height = 2.0
slot_depth = 5.0

# Derived dimensions
inner_radius_start = outer_radius_start - wall_thickness
inner_radius_end = outer_radius_end - wall_thickness
mid_y = elbow_length / 2.0
outer_mid = outer_radius_start + (outer_radius_end - outer_radius_start) * (mid_y / elbow_length)
inner_mid = inner_radius_start + (inner_radius_end - inner_radius_start) * (mid_y / elbow_length)
mid_radius = (outer_mid + inner_mid) / 2.0

# Base elbow solid by revolving a conical sector
elbow = (
    cq.Workplane("XZ")
    .moveTo(inner_radius_start, 0)
    .lineTo(outer_radius_start, 0)
    .lineTo(outer_radius_end, elbow_length)
    .lineTo(inner_radius_end, elbow_length)
    .close()
    .revolve(elbow_angle)
)
# Add a small chamfer on one representative radial edge for safety
elbow = elbow.edges().first().chamfer(chamfer_size)

# Through pin hole perpendicular to the elbow axis at mid-length
pin_hole = (
    cq.Workplane()
    .transformed(offset=(mid_radius, mid_y, 0), rotate=(0, 90, 0))
    .circle(pin_hole_radius)
    .extrude(elbow_length * 2, both=True)
)

# Slot relief on outer surface at mid-length
slot = (
    cq.Workplane("XZ")
    .center(outer_mid - slot_depth / 2.0, mid_y)
    .rect(slot_depth, slot_height)
    .extrude(wall_thickness * 2, both=True)
)

# Assemble features
result = elbow.cut(pin_hole).cut(slot)
