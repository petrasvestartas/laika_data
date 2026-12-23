import cadquery as cq
import math
scale = 0.5
bore_diameter_real = 150.0
bore_diameter = bore_diameter_real * scale
bore_radius = bore_diameter / 2.0
outer_diameter_real = 200.0
outer_diameter = outer_diameter_real * scale
outer_radius = outer_diameter / 2.0
shoulder_width_real = 5.0
shoulder_width = shoulder_width_real * scale
shoulder_extra_real = 5.0
shoulder_extra = shoulder_extra_real * scale
collar_length_real = 30.0
collar_length = collar_length_real * scale
fillet_radius_real = 2.0
fillet_radius = fillet_radius_real * scale
mount_hole_diameter_real = 6.0
mount_hole_diameter = mount_hole_diameter_real * scale
mount_radius = (outer_radius + bore_radius) / 2.0
keyway_width_real = 4.0
keyway_width = keyway_width_real * scale
keyway_length_real = 20.0
keyway_length = keyway_length_real * scale
wall_thickness = outer_radius - bore_radius
profile = (
    cq.Workplane("XZ")
    .moveTo(outer_radius + shoulder_extra, 0)
    .lineTo(outer_radius + shoulder_extra, shoulder_width)
    .lineTo(outer_radius, shoulder_width)
    .lineTo(outer_radius, collar_length)
    .lineTo(bore_radius, collar_length)
    .lineTo(bore_radius, 0)
    .close()
)
solid = profile.revolve()
solid = solid.edges().fillet(fillet_radius)
keyway = (
    cq.Workplane("YZ")
    .center(outer_radius, collar_length / 2.0)
    .rect(keyway_width, keyway_length)
    .extrude(wall_thickness + 1.0)
)
solid = solid.cut(keyway)
mount_points = []
for angle in [0, math.pi / 2, math.pi, 3 * math.pi / 2]:
    x = mount_radius * math.cos(angle)
    y = mount_radius * math.sin(angle)
    mount_points.append((x, y))
solid = (
    solid
    .faces(">Z")
    .workplane()
    .pushPoints(mount_points)
    .hole(mount_hole_diameter)
)
result = solid