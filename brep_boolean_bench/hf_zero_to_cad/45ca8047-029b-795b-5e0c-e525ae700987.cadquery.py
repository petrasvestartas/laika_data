import cadquery as cq
from math import tan, radians

base_length = 80.0
base_width = 30.0
base_thickness = 5.0
lip_height = 6.0
lip_length = 12.0
lip_taper_angle_deg = 15.0
clearance_hole_diameter = 8.0
clearance_hole_offset_y = 0.0
chamfer_size = 1.0
rib_width = 6.0
rib_height = 3.0
rib_spacing = 15.0

lip_taper_offset = lip_height * tan(radians(lip_taper_angle_deg))

profile = (
    cq.Workplane("XY")
    .moveTo(-base_length/2, -base_width/2)
    .lineTo(base_length/2, -base_width/2)
    .lineTo(base_length/2, base_width/2 - lip_length)
    .lineTo(base_length/2 + lip_taper_offset, base_width/2)
    .lineTo(-base_length/2, base_width/2)
    .close()
)

base = profile.extrude(base_thickness)

ribs = (
    cq.Workplane("XY")
    .pushPoints([
        (-base_length/2 + rib_spacing, -base_width/2 + rib_width/2),
        ( base_length/2 - rib_spacing, -base_width/2 + rib_width/2),
        (-base_length/2 + rib_spacing,  base_width/2 - rib_width/2),
        ( base_length/2 - rib_spacing,  base_width/2 - rib_width/2)
    ])
    .rect(rib_width, rib_height)
    .extrude(base_thickness/2)
)

result = (
    base
    .union(ribs)
    .workplane(offset=base_thickness)
    .center(0, clearance_hole_offset_y)
    .hole(clearance_hole_diameter)
    .edges("|Z")
    .chamfer(chamfer_size)
    .edges("|Z")
    .fillet(chamfer_size/2)
)
