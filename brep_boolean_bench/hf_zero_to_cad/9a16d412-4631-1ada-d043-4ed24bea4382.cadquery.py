import cadquery as cq

panel_width = 100.0
panel_height = 70.0
panel_thickness = 5.0
edge_chamfer = 1.0
rib_thickness = 2.0
rib_height = 3.0
mount_hole_diameter = 5.0
clearance_hole_diameter = 3.0
clearance_hole_spacing = 10.0
clearance_hole_array_start_x = -35.0
clearance_hole_array_y = 0.0
slot_width = 12.0
slot_height = 8.0
slot_center_x = 0.0
slot_center_y = -20.0
keyhole_radius = 4.0
keyhole_rect_width = 6.0
keyhole_rect_height = 10.0
keyhole_center_x = 30.0
keyhole_center_y = 15.0

# Base plate
result = cq.Workplane("XY").box(panel_width, panel_height, panel_thickness)

# Edge chamfer
result = result.edges("|Z").chamfer(edge_chamfer)

# Corner ribs (L-shaped)
rib_profile = (
    cq.Workplane("XY")
    .polyline([(-rib_thickness/2, -rib_thickness/2),
               (rib_height - rib_thickness/2, -rib_thickness/2),
               (rib_height - rib_thickness/2, rib_thickness/2),
               (-rib_thickness/2, rib_thickness/2)])
    .close()
    .extrude(rib_thickness)
)

corners = [
    ( panel_width/2 - rib_height/2,  panel_height/2 - rib_height/2),
    (-panel_width/2 + rib_height/2,  panel_height/2 - rib_height/2),
    ( panel_width/2 - rib_height/2, -panel_height/2 + rib_height/2),
    (-panel_width/2 + rib_height/2, -panel_height/2 + rib_height/2),
]
for cx, cy in corners:
    result = result.union(rib_profile.translate((cx, cy, 0)))

# Mounting clearance holes at corners
for mx, my in corners:
    result = result.workplane(offset=panel_thickness/2).center(mx, my).hole(mount_hole_diameter)

# Central slot cutout
result = result.workplane(offset=panel_thickness/2).center(slot_center_x, slot_center_y).rect(slot_width, slot_height).cutBlind(-panel_thickness)

# Keyhole boss (circular head + rectangular neck)
head = cq.Workplane("XY").center(keyhole_center_x, keyhole_center_y).circle(keyhole_radius).extrude(panel_thickness)
neck = cq.Workplane("XY").center(keyhole_center_x, keyhole_center_y - keyhole_radius - keyhole_rect_height/2).rect(keyhole_rect_width, keyhole_rect_height).extrude(panel_thickness)
result = result.union(head).union(neck)

# Linear array of eight Ø3 clearance holes
points = [(clearance_hole_array_start_x + i*clearance_hole_spacing, clearance_hole_array_y) for i in range(8)]
result = result.workplane(offset=panel_thickness/2).pushPoints(points).hole(clearance_hole_diameter)
