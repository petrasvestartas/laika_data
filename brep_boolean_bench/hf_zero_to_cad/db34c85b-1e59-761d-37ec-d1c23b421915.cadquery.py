import cadquery as cq

outer_radius = 40.0
clamp_length = 70.0
wall_thickness = 4.0
lip_height = 8.0
lip_thickness = 4.0
split_gap = 3.0
mount_hole_dia = 5.0
mount_spacing = 40.0
rib_height = 12.0
rib_offset = 10.0

base = cq.Workplane('XY').circle(outer_radius).extrude(clamp_length)
lip_cyl = cq.Workplane('XY').circle(outer_radius + lip_height).extrude(lip_thickness)
sphere_center_z = clamp_length + lip_thickness/2
lip_rounded = lip_cyl.intersect(cq.Workplane('XY').center(outer_radius, sphere_center_z).sphere(lip_height)).val()
combined = base.union(lip_rounded)
hollow = combined.shell(wall_thickness)
inner_radius = outer_radius - wall_thickness
rib = hollow.faces('>Z').workplane().circle(inner_radius - rib_offset).extrude(rib_height)
hollow = hollow.union(rib)
slot = cq.Workplane('XZ').center(outer_radius - split_gap/2, 0).rect(split_gap, clamp_length).extrude(2*wall_thickness)
hollow = hollow.cut(slot)
hollow = hollow.faces('>Z').workplane().pushPoints([(mount_spacing/2, 0), (-mount_spacing/2, 0)]).hole(mount_hole_dia)
result = hollow