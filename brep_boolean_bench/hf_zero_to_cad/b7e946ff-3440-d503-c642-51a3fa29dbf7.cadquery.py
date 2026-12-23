import cadquery as cq

# Parameters
panel_length = 100.0
panel_width = 60.0
panel_thickness = 5.0
rib_height = 8.0
rib_width = 20.0
rib_offset = 10.0
hole_radius = 4.0  # pentagon circumradius
spacing_x = 15.0
spacing_y = 20.0
num_cols = 5
num_rows = 4
mount_hole_dia = 6.0
mount_margin = 10.0
edge_chamfer = 1.0

# Generate staggered pentagon hole centers
points = []
for row in range(num_rows):
    y = -panel_width/2 + spacing_y/2 + row * spacing_y
    x_offset = (spacing_x/2) if (row % 2 == 1) else 0.0
    for col in range(num_cols):
        x = -panel_length/2 + spacing_x/2 + x_offset + col * spacing_x
        # Ensure points stay within panel bounds
        if abs(x) <= panel_length/2 - spacing_x/2 and abs(y) <= panel_width/2 - spacing_y/2:
            points.append((x, y))

# Base panel with a central rib
result = (
    cq.Workplane("XY")
    .box(panel_length, panel_width, panel_thickness)
    # Add central rib on front face
    .faces(">Z")
    .workplane()
    .center(0, rib_offset)
    .rect(rib_width, rib_height)
    .extrude(panel_thickness)
    # Chamfer outer edges for safety
    .edges("<<Z")
    .chamfer(edge_chamfer)
    # Mounting holes at both ends, centered vertically
    .faces("<Z")
    .workplane()
    .center(-panel_length/2 + mount_margin, 0)
    .hole(mount_hole_dia)
    .center(panel_length - 2*mount_margin, 0)
    .hole(mount_hole_dia)
    # Staggered pentagon holes through the panel
    .faces(">Z")
    .workplane()
    .pushPoints(points)
    .polygon(5, hole_radius)
    .cutThruAll()
)
