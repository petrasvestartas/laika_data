import cadquery as cq

# Parameters
panel_width = 80.0
panel_height = 100.0
panel_thickness = 5.0
panel_tab_length = 15.0
hole_diameter = 12.0
hole_count = 6
edge_margin = 10.0
fillet_radius = 0.5
rib_height = 2.0
rib_width = 30.0
rib_thickness = 2.0

# Derived values
hole_spacing = (panel_width - 2 * edge_margin) / (hole_count - 1)
hole_positions_x = [(-panel_width/2 + edge_margin) + i * hole_spacing for i in range(hole_count)]

# Create base panel sketch with a side tab
base_profile = (
    cq.Workplane('XY')
    .moveTo(-panel_width/2, -panel_height/2)
    .lineTo(panel_width/2, -panel_height/2)
    .lineTo(panel_width/2 + panel_tab_length, 0)
    .lineTo(panel_width/2, panel_height/2)
    .lineTo(-panel_width/2, panel_height/2)
    .close()
)

# Extrude panel
result = base_profile.extrude(panel_thickness)

# Add a central rib for stiffness
result = (
    result.faces('>Z')
    .workplane()
    .center(0, 0)
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
)

# Drill linear array of clearance holes through the panel
for x in hole_positions_x:
    result = (
        result.faces('>Z')
        .workplane()
        .center(x, 0)
        .hole(hole_diameter)
    )

# Apply a small fillet to all outer edges
result = result.edges().fillet(fillet_radius)
