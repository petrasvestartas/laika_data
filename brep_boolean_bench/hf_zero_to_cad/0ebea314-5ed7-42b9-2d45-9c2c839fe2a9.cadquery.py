import cadquery as cq
import math
# Parameters
flange_diameter = 80.0
flange_thickness = 5.0
rib_count = 6
rib_width = 6.0
rib_thickness = 2.0
rib_height = 12.0
rib_offset = 5.0
lip_height = 20.0
lip_extension = 15.0
clearance_hole_diameter = 10.0
fillet_radius = 0.5
chamfer_distance = 1.0
base_hole_diameter = 4.0
base_hole_rows = 2
base_hole_cols = 3
base_hole_spacing = 20.0
# Base flange
result = cq.Workplane("XY").circle(flange_diameter/2).extrude(flange_thickness)
# Ribs around flange
rib_plane = result.faces(">Z").workplane()
rib_radius = flange_diameter/2 - rib_offset
rib = (
    rib_plane
    .polarArray(rib_radius, startAngle=0, angle=360, count=rib_count)
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
)
result = result.union(rib)
# Conical lip profile and revolve
lip_start_radius = flange_diameter/2
lip_end_radius = lip_start_radius + lip_extension
lip_profile = (
    cq.Workplane("XZ").moveTo(lip_start_radius, 0).lineTo(lip_end_radius, lip_height).lineTo(lip_start_radius, lip_height).close()
)
lip = lip_profile.revolve()
result = result.union(lip)
# Central clearance hole
result = result.faces(">Z").workplane().hole(clearance_hole_diameter)
# Fillet transition between lip and flange (vertical edges)
result = result.edges("|Z").fillet(fillet_radius)
# Chamfer outer rim of flange (top horizontal edges)
result = result.edges(">Z").chamfer(chamfer_distance)
# Base mounting hole pattern on bottom face
result = result.faces("<Z").workplane().rarray(base_hole_spacing, base_hole_spacing, base_hole_cols, base_hole_rows, center=True).hole(base_hole_diameter)
