import cadquery as cq

# Parameters
base_radius = 30.0
base_height = 10.0
grip_radius = 45.0
grip_height = 40.0
top_outer_offset = 5.0
cavity_radius = 10.0
cavity_depth = 35.0
mount_hole_diameter = 6.0
mount_hole_spacing = 30.0
chamfer_dist = 1.0
split_plane = cq.Plane.YZ

# Profile sketch and revolve
profile = (
    cq.Workplane("XY")
    .lineTo(base_radius, 0)
    .lineTo(base_radius, base_height)
    .lineTo(grip_radius, base_height)
    .threePointArc(
        (grip_radius + top_outer_offset, base_height + grip_height / 2),
        (grip_radius + top_outer_offset, base_height + grip_height)
    )
    .lineTo(0, base_height + grip_height)
    .close()
)
knob = profile.revolve()

# Cavity for wiring
cavity = (
    cq.Workplane("XY")
    .center(0, base_height + grip_height / 2)
    .cylinder(cavity_depth, cavity_radius)
)
knob = knob.cut(cavity)

# Mounting holes on top surface
knob = (
    knob.faces(">Z").workplane()
    .pushPoints([(-mount_hole_spacing / 2, 0), (mount_hole_spacing / 2, 0)])
    .hole(mount_hole_diameter)
)

# Chamfer edges for safety
knob = knob.edges("|X").chamfer(chamfer_dist)

# Split the body into two halves for wiring seam
result = knob.split(split_plane)
