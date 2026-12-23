import cadquery as cq
import numpy as np

clip_length = 80.0
clip_width = 30.0
clip_thickness = 5.0
wall_thickness = 0.8
fillet_radius = 0.3
notch_width = 10.0
notch_height = 5.0
rib_width = 2.0
rib_depth = 2.0
rib_height = clip_thickness - 2 * wall_thickness
rib_spacing_x = 12.0
rib_spacing_y = 12.0

half_length = clip_length / 2
half_width = clip_width / 2

profile = (
    cq.Workplane("XY")
    .moveTo(-half_length, -half_width)
    .lineTo(-half_length, half_width)
    .lineTo(half_length - notch_width, half_width)
    .threePointArc((half_length, half_width - notch_height), (half_length, -half_width))
    .lineTo(-half_length, -half_width)
    .close()
    .wire()
)

result = (
    profile
    .extrude(clip_thickness)
    .shell(wall_thickness)
    .edges()
    .fillet(fillet_radius)
)

interior_wp = result.faces('>Z').workplane(offset=-wall_thickness)

x_start = -half_length + wall_thickness + rib_spacing_x / 2
x_end = half_length - wall_thickness
y_start = -half_width + wall_thickness + rib_spacing_y / 2
y_end = half_width - wall_thickness

x_positions = np.arange(x_start, x_end, rib_spacing_x)
y_positions = np.arange(y_start, y_end, rib_spacing_y)

for x in x_positions:
    for y in y_positions:
        rib = (
            interior_wp
            .center(x, y)
            .rect(rib_width, rib_depth)
            .extrude(rib_height)
        )
        result = result.union(rib)

result