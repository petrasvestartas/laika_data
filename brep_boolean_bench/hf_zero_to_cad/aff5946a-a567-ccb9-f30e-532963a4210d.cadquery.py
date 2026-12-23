
import cadquery as cq
cover_diameter = 80.0
cover_height = 8.0
wall_thickness = 2.0
rim_chamfer = 0.5
snap_tab_width = 6.0
snap_tab_height = 2.0
snap_tab_count = int(360 / 20)

base = cq.Workplane("XY").circle(cover_diameter / 2).extrude(cover_height)
shell = base.shell(-wall_thickness)

# create one snap tab
tab = (
    cq.Workplane("YZ")
    .center(cover_diameter / 2 + snap_tab_height / 2, 0)
    .rect(snap_tab_width, cover_height)
    .extrude(snap_tab_height, combine=False)
)

# array of tabs around circumference
tabs = cq.Workplane("XY")
for i in range(snap_tab_count):
    angle = i * (360.0 / snap_tab_count)
    rotated = tab.rotate((0, 0, 0), (0, 0, 1), angle)
    tabs = tabs.union(rotated) if i else rotated

# combine shell and tabs
result = shell.union(tabs)

# chamfer outer rim on top edge
result = result.edges(">Z").chamfer(rim_chamfer)
