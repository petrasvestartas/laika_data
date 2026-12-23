import cadquery as cq

# Parameters
leg_length = 80.0
leg_width = 15.0
leg_thickness = 8.0
base_width = 30.0
base_thickness = leg_thickness
mount_hole_diameter = 6.0
counterbore_diameter = 12.0
counterbore_depth = 4.0
fillet_radius = 2.0
rib_height = 20.0
rib_width = 6.0
rib_base_ratio = 0.4
slot_width = 4.0
slot_length = 40.0
slot_depth = leg_thickness / 2
mount_offset_x = 5.0
mount_offset_y = 30.0

# Derived rib positions
rib_base_y = leg_length * rib_base_ratio
rib_top_y = rib_base_y + rib_height

# Composite L‑profile with rib (counter‑clockwise)
points = [
    (0, 0),
    (leg_width, 0),
    (leg_width, rib_base_y),
    (leg_width + rib_width, rib_base_y),
    (leg_width + rib_width, rib_top_y),
    (leg_width, rib_top_y),
    (leg_width, leg_length - base_thickness),
    (base_width, leg_length - base_thickness),
    (base_width, leg_length),
    (0, leg_length),
]

# Base solid extrusion
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(leg_thickness)
)

# Slot cut through vertical leg for wiring
slot_center_y = leg_length * 0.35
result = (
    result
    .faces(">X")
    .workplane()
    .center(0, slot_center_y)
    .rect(slot_width, slot_length)
    .cutBlind(-slot_depth)
)

# Counterbored mounting hole on horizontal base (+Z face)
mount_x = base_width - mount_offset_x
mount_y = mount_offset_y
result = (
    result
    .faces(">Z")
    .workplane()
    .center(mount_x - base_width / 2, mount_y - leg_length / 2)
    .circle(counterbore_diameter / 2)
    .cutBlind(-counterbore_depth)
)

# Through hole for fastener centre (same location)
result = (
    result
    .faces(">Z")
    .workplane()
    .center(mount_x - base_width / 2, mount_y - leg_length / 2)
    .hole(mount_hole_diameter)
)

# Fillet base edges (edges of bottom face)
result = result.faces("<Z").edges().fillet(fillet_radius)
