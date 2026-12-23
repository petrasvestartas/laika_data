import cadquery as cq
import math
outer_diameter_base = 80.0
outer_diameter_top = 30.0
height = 70.0
wall_thickness = 2.0
rib_thickness = 4.0
rib_height = 10.0
rib_count = 12
chamfer_size = 0.5
base_radius = outer_diameter_base / 2.0
top_radius = outer_diameter_top / 2.0
taper_angle = math.degrees(math.atan((top_radius - base_radius) / height))
cone_solid = (cq.Workplane("XY")
    .circle(base_radius)
    .extrude(height, taper=taper_angle)
)
thin_shell = cone_solid.faces(">Z").shell(wall_thickness)
# create a single rib positioned at mid‑height, extending radially outward
mid_z = height / 2.0
rib = (cq.Workplane("XY")
    .center(base_radius - wall_thickness - rib_thickness/2.0, 0)
    .rect(rib_thickness, rib_height)
    .extrude(height)
    .translate((0, 0, -height/2.0 + rib_height/2.0))
)
# pattern ribs around the circumference
rib_pattern = cq.Workplane("XY")
for i in range(rib_count):
    angle = 360.0 / rib_count * i
    rib_pattern = rib_pattern.union(rib.rotate((0,0,0), (0,0,1), angle))
result = thin_shell.union(rib_pattern).edges("|Z").chamfer(chamfer_size)
