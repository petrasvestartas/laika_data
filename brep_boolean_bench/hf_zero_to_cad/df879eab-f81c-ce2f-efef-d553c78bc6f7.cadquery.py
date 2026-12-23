import cadquery as cq

# Parameters
housing_width = 80.0
housing_height = 50.0
cover_thickness = 5.0
corner_radius = 2.0
vent_spacing_x = 12.0
vent_spacing_y = 12.0
vent_width = 6.0
vent_height = 6.0
rib_thickness = 2.0
rib_height = 3.0
rib_spacing = 20.0
snap_latch_width = 10.0
snap_latch_height = 15.0
snap_latch_thickness = 2.0
flex_length = 12.0
flex_thickness = 2.0
hook_width = 4.0
hook_height = 3.0

# Base plate with rounded corners (fillet after extrusion)
base_plate = (
    cq.Workplane("XY")
    .rect(housing_width, housing_height)
    .extrude(cover_thickness)
    .edges("|X or |Y")
    .fillet(corner_radius)
)

# Add vent pattern (grid of rectangular cutouts) on top surface
base_with_vents = (
    base_plate.faces("+Z").workplane()
    .rarray(
        vent_spacing_x,
        vent_spacing_y,
        int((housing_width - 2 * vent_spacing_x) // vent_spacing_x),
        int((housing_height - 2 * vent_spacing_y) // vent_spacing_y),
        center=True,
    )
    .rect(vent_width, vent_height)
    .cutBlind(cover_thickness + 0.1)
)

# Internal ribs for stiffness (grid along X direction) on top face
rib_pattern = (
    base_with_vents.faces("+Z").workplane()
    .rarray(
        rib_spacing, 0,
        int((housing_width - 2 * corner_radius) // rib_spacing),
        1,
        center=True,
    )
    .rect(rib_thickness, housing_height - 2 * corner_radius)
    .extrude(rib_height)
)

# Snap‑fit latch assembly on +X side
# Main tab
main_tab = (
    base_with_vents.faces("+X").workplane()
    .center(0, 0)
    .rect(snap_latch_thickness, snap_latch_height)
    .extrude(snap_latch_width)
)
# Flex beam extending downward from the tab
flex_beam = (
    base_with_vents.faces("+X").workplane()
    .center(0, -snap_latch_height / 2 - flex_length / 2)
    .rect(flex_thickness, flex_length)
    .extrude(snap_latch_width)
)
# Hook at the end of the flex beam for snap engagement
hook = (
    base_with_vents.faces("+X").workplane()
    .center(0, -snap_latch_height / 2 - flex_length - hook_height / 2)
    .rect(hook_width, hook_height)
    .extrude(snap_latch_width)
)

latch_assembly = main_tab.union(flex_beam).union(hook)

# Combine all features into final part
result = base_with_vents.union(rib_pattern).union(latch_assembly)
