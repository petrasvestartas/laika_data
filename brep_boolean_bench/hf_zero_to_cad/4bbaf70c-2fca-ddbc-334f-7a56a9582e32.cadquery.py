import cadquery as cq
import math

# Parameters
cover_outer_diameter = 80.0
cover_height = 30.0
wall_thickness = 8.0
vent_width = 40.0
vent_length = 12.0
vent_depth = 6.0
vent_offset_x = 20.0
fillet_radius = 4.0
insert_diameter = 12.0
insert_length = 16.0
thread_hole_diameter = 10.0
rib_cyl_radius = 3.0
rib_cyl_height = 5.0
rib_cyl_count = 8
# Mounting tab
tab_width = 30.0
tab_height = 6.0
tab_thickness = 4.0
tab_hole_diameter = 3.0
tab_hole_offset = 10.0

# Base cylinder
base = (
    cq.Workplane("XY")
    .circle(cover_outer_diameter / 2)
    .extrude(cover_height)
)

# Uniform wall thickness
shell = base.shell(-wall_thickness)

# Vent channel cut from top surface, offset in X
vent = (
    shell.faces(">Z")
    .workplane()
    .center(vent_offset_x, 0)
    .rect(vent_width, vent_length)
    .cutBlind(-vent_depth)
)
vent = vent.edges("|Z").fillet(fillet_radius)

# Reinforcement ribs as cylindrical bosses around outer circumference
rib_center_radius = cover_outer_diameter / 2 + rib_cyl_height / 2
rib_base = (
    cq.Workplane("XY")
    .circle(rib_cyl_radius)
    .extrude(rib_cyl_height)
)
rib_instances = []
for i in range(rib_cyl_count):
    angle = 2 * math.pi * i / rib_cyl_count
    x = rib_center_radius * math.cos(angle)
    y = rib_center_radius * math.sin(angle)
    rib_instances.append(rib_base.translate((x, y, 0)))
# Combine all rib instances
rib_pattern = rib_instances[0]
for rib in rib_instances[1:]:
    rib_pattern = rib_pattern.union(rib)

# Mounting tab on outer surface at mid-height
tab = (
    cq.Workplane("XY")
    .center(cover_outer_diameter / 2 + tab_thickness / 2, cover_height / 2)
    .rect(tab_thickness, tab_width)
    .extrude(tab_height)
)
# Add two clearance holes in tab
tab = (
    tab.faces("<Z")
    .workplane()
    .pushPoints([(-tab_width / 2 + tab_hole_offset, 0), (tab_width / 2 - tab_hole_offset, 0)])
    .hole(tab_hole_diameter)
)

# Threaded socket insert placed on interior bottom
insert = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(insert_diameter / 2)
    .extrude(insert_length)
    .translate((0, 0, wall_thickness))
)
# Thread clearance hole through the insert
insert = (
    insert.faces(">Z")
    .workplane()
    .hole(thread_hole_diameter)
)

# Combine all features
result = (
    vent
    .union(rib_pattern)
    .union(tab)
    .union(insert)
)
