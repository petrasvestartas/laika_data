import cadquery as cq

outer_radius_top = 30.0
outer_radius_mid = 20.0
outer_radius_bottom = 15.0
wall_thickness = 3.0
height_top = 10.0
height_mid = 8.0
height_bottom = 12.0
hole_radius = 5.0
blind_hole_depth = height_top + height_mid/2
fillet_radius = 1.0
pocket_width = 6.0
pocket_length = 12.0
pocket_depth = 4.0

inner_radius = outer_radius_bottom - wall_thickness
total_height = height_top + height_mid + height_bottom

profile = [
    (inner_radius, 0),
    (outer_radius_bottom, 0),
    (outer_radius_bottom, height_bottom),
    (outer_radius_mid, height_bottom),
    (outer_radius_mid, height_bottom + height_mid),
    (outer_radius_top, height_bottom + height_mid),
    (outer_radius_top, total_height),
    (inner_radius, total_height),
    (inner_radius, 0)
]

# Base solid by revolving profile
base = (
    cq.Workplane('XZ')
    .polyline(profile)
    .close()
    .revolve()
    .faces('<Z')
    .edges()
    .chamfer(fillet_radius)
)

# Blind hole: cylinder cut from top surface
blind_hole = (
    cq.Workplane('XY')
    .center(0, 0)
    .circle(hole_radius)
    .extrude(-blind_hole_depth)
    .translate((0, 0, total_height))
)

# Side pocket: rectangular block intersecting side wall at mid height
pocket = (
    cq.Workplane('XY')
    .center(0, 0)
    .rect(pocket_width, pocket_length)
    .extrude(pocket_depth)
    .translate((outer_radius_mid - pocket_depth/2, 0, height_bottom + height_mid/2))
)

result = base.cut(blind_hole).cut(pocket)
