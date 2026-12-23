import cadquery as cq
import math
outer_radius = 45
shell_height = 30
wall_thickness = 3
rib_height = 5
rib_thickness = 2
vent_hole_diameter = 4
vent_rows = 5
vent_cols = 8
chamfer_depth = 0.5
r_out = outer_radius
r_in = outer_radius - wall_thickness
profile = (
    cq.Workplane("XZ")
    .moveTo(r_in, 0)
    .lineTo(r_in, shell_height - rib_height)
    .lineTo(r_in + rib_thickness, shell_height - rib_height)
    .lineTo(r_in + rib_thickness, shell_height)
    .lineTo(r_out, shell_height)
    .threePointArc((0, shell_height/2), (r_out, 0))
    .lineTo(r_in, 0)
    .close()
)
result = profile.revolve()
result = result.edges("<Z").chamfer(chamfer_depth)
hole_radius = vent_hole_diameter/2
radial_offset = outer_radius - wall_thickness/2
hole_points = []
for j in range(vent_cols):
    theta = 2*math.pi*j/vent_cols
    x = radial_offset*math.cos(theta)
    y = radial_offset*math.sin(theta)
    hole_points.append((x, y))
start_z = rib_height + (shell_height - rib_height)*0.1
end_z = shell_height - (shell_height - rib_height)*0.1
z_positions = []
if vent_rows > 1:
    dz = (end_z - start_z)/(vent_rows-1)
    for i in range(vent_rows):
        z_positions.append(start_z + i*dz)
else:
    z_positions.append((start_z+end_z)/2)
for z in z_positions:
    result = result.cut(
        cq.Workplane("XY")
        .workplane(offset=z)
        .pushPoints(hole_points)
        .circle(hole_radius)
        .extrude(wall_thickness+0.2)
    )
