import cadquery as cq

# Dimensions (units scaled, max 100)
base_width = 80.0
base_depth = 50.0
base_thickness = 8.0
clip_finger_thickness = 6.0
clip_finger_length = 30.0
clip_finger_radius = 3.0
clip_depth = base_thickness
insert_center_x = -base_width/2 + 12.0
insert_center_y = 0.0
insert_diameter = 10.0
insert_length = 20.0
thread_pitch = 2.0
thread_depth = 0.8
chamfer_distance = 1.5

# Base plate
base = (
    cq.Workplane("XY")
    .rect(base_width, base_depth)
    .extrude(base_thickness)
)

# Clip finger profile in YZ plane, to be extruded in +X direction
clip_profile = (
    cq.Workplane("YZ")
    .moveTo(0, 0)
    .lineTo(clip_finger_thickness, 0)
    .lineTo(clip_finger_thickness, clip_finger_length - clip_finger_radius)
    .threePointArc((clip_finger_thickness/2, clip_finger_length), (0, clip_finger_length))
    .close()
)

# Add clip to base side
clip_body = (
    base
    .faces(">X")
    .workplane()
    .add(clip_profile.extrude(clip_depth))
)

# Create threaded insert hole (cylindrical cavity)
with_hole = (
    clip_body
    .faces(">Z")
    .workplane()
    .center(insert_center_x, insert_center_y)
    .hole(insert_diameter, depth=insert_length)
)

# Helical path for thread (centered at origin)
helix_wire = cq.Wire.makeHelix(pitch=thread_pitch, height=insert_length, radius=insert_diameter/2 - thread_depth)

# Thread triangular profile in XZ plane
thread_profile = (
    cq.Workplane("XZ")
    .polyline([
        (0, 0),
        (thread_depth, thread_pitch/4),
        (0, thread_pitch/2)
    ])
    .close()
)

# Sweep thread profile along helix to create thread solid, then translate to insert location
thread_solid = (
    thread_profile
    .sweep(helix_wire, multisection=False)
    .translate((insert_center_x, insert_center_y, 0))
)

# Subtract thread from the part to leave internal thread geometry
result = (
    with_hole
    .cut(thread_solid)
    .edges("|Z")
    .chamfer(chamfer_distance)
)
