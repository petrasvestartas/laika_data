import cadquery as cq

panel_width = 80.0
panel_height = 100.0
panel_thickness = 5.0
rib_height = 20.0
rib_thickness = 10.0
fillet_radius = 2.0
hole_diameter = 12.3
hole_count = 5
hole_spacing = 15.0

# Create base panel with reinforced rib on top edge
profile_points = [
    (0, 0),
    (panel_width, 0),
    (panel_width, panel_height - rib_height),
    (panel_width - rib_thickness, panel_height - rib_height),
    (panel_width - rib_thickness, panel_height),
    (0, panel_height),
    (0, 0)
]

result = (
    cq.Workplane("XY")
    .polyline(profile_points)
    .close()
    .extrude(panel_thickness)
)

# Fillet the vertical edges where rib meets panel
result = result.edges("|Z").fillet(fillet_radius)

# Linear pattern of tapped holes on the reinforced edge (centered on rib)
result = (
    result.faces("<Z")
    .workplane()
    .center(panel_width/2 - (hole_count-1)*hole_spacing/2, panel_height - rib_height/2)
    .rarray(hole_spacing, 0, hole_count, 1)
    .hole(hole_diameter)
)
