import cadquery as cq

# Parameters
clamp_length = 80.0
clamp_width = 50.0
leg_thickness = 8.0
base_height = leg_thickness
body_depth = 12.0
tab_width = 12.0
tab_height = 20.0
tab_fillet = 0.5
hole_diameter = 4.0
hole_offset = 6.0
rib_height = 4.0
rib_width = 6.0

# Main double-L body profile (2D) and extrusion
main_profile = (
    cq.Workplane('XY')
    .polyline([
        (0, 0),
        (clamp_length, 0),
        (clamp_length, base_height),
        (clamp_length - leg_thickness, base_height),
        (clamp_length - leg_thickness, clamp_width),
        (leg_thickness, clamp_width),
        (leg_thickness, base_height),
        (0, base_height),
        (0, 0)
    ])
    .close()
    .extrude(body_depth)
)

# Left mounting tab (extruded separately for filleting)
left_tab = (
    cq.Workplane('XY')
    .rect(tab_height, tab_width)
    .translate((-tab_height/2, base_height + tab_width/2, 0))
    .extrude(body_depth)
    .edges()
    .fillet(tab_fillet)
)

# Right mounting tab
right_tab = (
    cq.Workplane('XY')
    .rect(tab_height, tab_width)
    .translate((clamp_length + tab_height/2, base_height + tab_width/2, 0))
    .extrude(body_depth)
    .edges()
    .fillet(tab_fillet)
)

# Combine body and tabs
combined = main_profile.union(left_tab).union(right_tab)

# Mounting holes on each tab
hole_cutter = (
    cq.Workplane('XY')
    .circle(hole_diameter/2)
    .extrude(body_depth + 1)
)

left_hole = hole_cutter.translate((-tab_height + hole_offset, base_height + tab_width/2, 0))
right_hole = hole_cutter.translate((clamp_length + tab_height - hole_offset, base_height + tab_width/2, 0))

combined = combined.cut(left_hole).cut(right_hole)

# Internal rib for stiffness (on inner side of base)
rib = (
    cq.Workplane('XY')
    .rect(rib_width, rib_height)
    .translate((clamp_length/2, base_height/2, 0))
    .extrude(body_depth/2)
)
combined = combined.union(rib)

result = combined