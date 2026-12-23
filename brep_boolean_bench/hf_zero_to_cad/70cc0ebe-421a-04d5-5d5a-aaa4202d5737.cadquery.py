import cadquery as cq

cap_base_diameter = 60.0
cap_base_thickness = 10.0
cap_entry_diameter = 30.0
cap_entry_length = 40.0
cap_shoulder_diameter = 45.0
cap_shoulder_length = 15.0
wall_thickness = 4.0
fillet_radius = 2.0
central_bore_diameter = 10.0
mount_hole_diameter = 5.0
mount_hole_radius = 25.0
mount_hole_count = 4
rib_thickness = 3.0
rib_height = 8.0
chamfer_distance = 1.0

base_radius = cap_base_diameter / 2.0
shoulder_radius = cap_shoulder_diameter / 2.0
entry_radius = cap_entry_diameter / 2.0
total_height = cap_base_thickness + cap_shoulder_length + cap_entry_length

outer = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(base_radius, 0)
    .lineTo(base_radius, cap_base_thickness)
    .threePointArc((base_radius - fillet_radius, cap_base_thickness + fillet_radius), (shoulder_radius, cap_base_thickness + fillet_radius))
    .lineTo(shoulder_radius, cap_base_thickness + cap_shoulder_length)
    .lineTo(entry_radius, total_height)
    .lineTo(0, total_height)
    .close()
    .revolve()
)

result = outer.shell(-wall_thickness)

result = result.faces(">Z").workplane().hole(central_bore_diameter)

result = result.faces("<Z").workplane().polarArray(mount_hole_radius, 0, 360, mount_hole_count).hole(mount_hole_diameter)

rib_outer = base_radius - wall_thickness / 2.0
rib_inner = rib_outer - rib_thickness
rib = (
    result.faces("<Z")
    .workplane()
    .circle(rib_outer)
    .circle(rib_inner)
    .extrude(rib_height)
)
result = result.union(rib)

result = result.edges(">Z").chamfer(chamfer_distance)
