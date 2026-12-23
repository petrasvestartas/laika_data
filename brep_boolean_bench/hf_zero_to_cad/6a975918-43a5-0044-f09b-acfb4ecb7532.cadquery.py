import cadquery as cq
import math
channel_height = 40.0
flange_width = 80.0
flange_thickness = 8.0
web_thickness = 6.0
length = 100.0
hole_diameter = 5.0
fillet_radius = 2.0
edge_chamfer = 0.8
rib_thickness = 4.0
rib_width = 6.0
rib_length = 15.0
rib_spacing = 12.0
mount_hole_dia = 4.0

# Base channel profile
profile = (
    cq.Workplane("XY")
    .moveTo(-flange_width/2, -channel_height/2)
    .lineTo(flange_width/2, -channel_height/2)
    .lineTo(flange_width/2, -channel_height/2 + flange_thickness)
    .lineTo(web_thickness/2, -channel_height/2 + flange_thickness)
    .lineTo(web_thickness/2, channel_height/2 - flange_thickness)
    .lineTo(flange_width/2, channel_height/2 - flange_thickness)
    .lineTo(flange_width/2, channel_height/2)
    .lineTo(-flange_width/2, channel_height/2)
    .lineTo(-flange_width/2, channel_height/2 - flange_thickness)
    .lineTo(-web_thickness/2, channel_height/2 - flange_thickness)
    .lineTo(-web_thickness/2, -channel_height/2 + flange_thickness)
    .lineTo(-flange_width/2, -channel_height/2 + flange_thickness)
    .close()
)

# Extrude length
result = profile.extrude(length)

# Fillet at web‑flange vertical junctions
result = result.edges("|Z").fillet(fillet_radius)

# Circular cutout through web, centered on web cross‑section
result = result.faces(">Z").workplane().center(0, 0).hole(hole_diameter)

# Mounting holes on top flange (two symmetric holes)
mount_x_offsets = [-flange_width/4, flange_width/4]
result = (
    result.faces(">Y").workplane()
    .pushPoints([(x, 0) for x in mount_x_offsets])
    .hole(mount_hole_dia)
)

# Ribs on positive X side of web (unioned to main solid)
available_web_height = channel_height - 2*flange_thickness
num_ribs = max(1, int(available_web_height // rib_spacing))
rib_wp = result.faces(">X").workplane()
ribs = (
    rib_wp.center(0, 0)
    .rarray(xSpacing=0, ySpacing=rib_spacing, xCount=1, yCount=num_ribs, center=True)
    .rect(rib_width, rib_length)
    .extrude(rib_thickness)
)
result = result.union(ribs)

# Chamfer outer top edges for safety
top_edges = result.faces(">Y").edges().filter(lambda e: abs(e.Center().x) > (web_thickness/2 + 0.1))
result = top_edges.chamfer(edge_chamfer)
