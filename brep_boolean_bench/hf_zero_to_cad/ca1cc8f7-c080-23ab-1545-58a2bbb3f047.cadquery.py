
import cadquery as cq

panel_width = 80.0
panel_height = 100.0
panel_thickness = 5.0
corner_chamfer = 4.0
hole_diameter = 5.0
hole_spacing = 12.0
hole_count = 6
hole_row_y = 50.0
rib_width = 8.0
rib_length = 30.0
rib_height = 3.0
rib_spacing = 20.0
boss_diameter = 20.0
boss_height = 6.0

# Base panel with composite profile
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(panel_width, 0)
    .lineTo(panel_width, panel_height - 20)
    .threePointArc((panel_width, panel_height), (panel_width - 20, panel_height))
    .lineTo(20, panel_height)
    .lineTo(0, panel_height - 20)
    .close()
)
result = profile.extrude(panel_thickness)

# Chamfer the top‑right corner edges on the front face
result = result.faces(">Z").edges(">X").chamfer(corner_chamfer)
result = result.faces(">Z").edges(">Y").chamfer(corner_chamfer)

# Linear pattern of through holes on the front face
for i in range(hole_count):
    x_pos = (i - (hole_count - 1) / 2) * hole_spacing
    result = (
        result.faces(">Z")
        .workplane()
        .center(x_pos, hole_row_y)
        .hole(hole_diameter)
    )

# Add two parallel ribs on the back side and fuse
for i in range(2):
    offset = (i - 0.5) * rib_spacing
    rib = (
        cq.Workplane("XY")
        .center(offset, panel_height / 2)
        .rect(rib_width, rib_length)
        .extrude(-rib_height)
    )
    result = result.union(rib)

# Add a central boss on the back side with a clearance hole and fuse
boss = (
    cq.Workplane("XY")
    .center(0, panel_height / 2)
    .circle(boss_diameter / 2)
    .extrude(-boss_height)
)
result = result.union(boss)

# Clearance hole through boss and panel
result = (
    result.faces("<Z")
    .workplane()
    .center(0, panel_height / 2)
    .hole(hole_diameter * 2)
)
