import cadquery as cq

outer_radius = 30.0
inner_radius = 20.0
cap_height = 30.0
flange_thickness = 5.0
flange_width = 15.0
chamfer_size = 2.0
thread_diameter = 8.0
thread_length = cap_height
thread_pitch = 2.0
thread_profile_height = 0.8
mount_hole_diameter = 5.0
mount_hole_spacing = 20.0

profile = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, 0)
    .lineTo(inner_radius, cap_height)
    .threePointArc(((inner_radius + outer_radius) / 2, cap_height + 5), (outer_radius, cap_height))
    .lineTo(outer_radius, flange_thickness)
    .lineTo(outer_radius + flange_width, flange_thickness)
    .lineTo(outer_radius + flange_width, 0)
    .close()
)

corner_cap = profile.revolve(90)
corner_cap = corner_cap.edges().chamfer(chamfer_size)

mount_positions = [
    (inner_radius + mount_hole_spacing / 2, 0),
    (outer_radius + flange_width - mount_hole_spacing / 2, 0)
]
corner_cap = (
    corner_cap.faces("<Z").workplane()
    .pushPoints(mount_positions)
    .hole(mount_hole_diameter)
)

cylinder_cut = cq.Workplane("XY").circle(thread_diameter / 2).extrude(thread_length)
corner_cap = corner_cap.cut(cylinder_cut)

thread_tri = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(thread_pitch / 2, thread_profile_height)
    .lineTo(thread_pitch, 0)
    .close()
)

helix_wire = cq.Wire.makeHelix(pitch=thread_pitch, height=thread_length, radius=thread_diameter / 2)
thread_sweep = thread_tri.sweep(helix_wire, multisection=False)
corner_cap = corner_cap.cut(thread_sweep)

result = corner_cap