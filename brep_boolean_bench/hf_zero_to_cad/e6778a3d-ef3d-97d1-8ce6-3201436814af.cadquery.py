import cadquery as cq

cap_height = 30.0
outer_diameter = 70.0
inner_diameter = 40.0
face_diameter = 30.0
face_height = 5.0
mount_hole_dia = 5.0
mount_hole_spacing = 40.0
chamfer_dist = 1.0
slot_height = 15.0
slot_depth = 10.0
slot_center_z = cap_height/2

outer_radius = outer_diameter/2
inner_radius = inner_diameter/2
face_radius = face_diameter/2

profile_points = [
    (0, 0),
    (outer_radius, 0),
    (outer_radius, cap_height - face_height),
    (inner_radius, cap_height - face_height),
    (inner_radius, 0)
]

main_cap = (
    cq.Workplane("XY")
    .polyline(profile_points)
    .close()
    .revolve()
)

boss = (
    cq.Workplane("XY")
    .workplane(offset=cap_height - face_height)
    .circle(face_radius)
    .extrude(face_height)
)

result = main_cap.union(boss)

result = result.edges("<<Z").chamfer(chamfer_dist)

result = (
    result.faces(">Z")
    .workplane()
    .pushPoints([
        (mount_hole_spacing/2, 0),
        (-mount_hole_spacing/2, 0)
    ])
    .hole(mount_hole_dia)
)

slot_profile = (
    cq.Workplane("XZ", origin=(0, 0, slot_center_z))
    .polyline([
        (outer_radius, -slot_height/2),
        (outer_radius - slot_depth, -slot_height/2 + slot_height*0.2),
        (inner_radius + slot_depth, slot_height/2 - slot_height*0.2),
        (inner_radius, slot_height/2)
    ])
    .close()
)
slot_solid = slot_profile.extrude(slot_depth)
result = result.cut(slot_solid)
