import cadquery as cq

# Parameters
base_length = 80.0
base_width = 30.0
base_thickness = 8.0
pocket_depth = 2.0
slot_length = 40.0
slot_width = 10.0
slot_offset_from_end = 20.0
hole_diameter = 4.0
countersink_diameter = 8.0
countersink_angle = 82.0
rib_height = 3.0
rib_thickness = 2.0
rib_spacing = 20.0
edge_chamfer = 1.0
inner_fillet_radius = 0.5

# Base extrude
result = (
    cq.Workplane('XY')
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Chamfer outer vertical edges
result = result.edges("|Z").chamfer(edge_chamfer)

# Interior pocket for weight reduction (centered)
result = (
    result.workplane(offset=base_thickness)
    .rect(base_length - 20, base_width - 20)
    .cutBlind(-pocket_depth)
)

# Belt slot cut through entire thickness
slot = cq.Sketch().slot(slot_length, slot_width)
result = (
    result.faces("+Z")
    .workplane()
    .center(-base_length/2 + slot_offset_from_end + slot_length/2, 0)
    .placeSketch(slot)
    .cutBlind(-base_thickness)
)

# Countersunk mounting holes (three equally spaced)
hole_positions = [
    -base_length/2 + slot_offset_from_end,
    0,
    base_length/2 - slot_offset_from_end,
]
for x in hole_positions:
    result = (
        result.faces("+Z")
        .workplane()
        .center(x, 0)
        .cskHole(hole_diameter, countersink_diameter, countersink_angle, depth=base_thickness)
    )

# Underside ribs for stiffness (aligned with slot region)
rib_count = int((base_length - 2 * slot_offset_from_end) / rib_spacing) + 1
for i in range(rib_count):
    x_pos = -base_length/2 + slot_offset_from_end + i * rib_spacing
    rib = (
        cq.Workplane('XY')
        .center(x_pos, 0)
        .rect(rib_thickness, base_width)
        .extrude(rib_height)
    )
    result = result.union(rib)

# Fillet all edges for functional safety
result = result.edges().fillet(inner_fillet_radius)
