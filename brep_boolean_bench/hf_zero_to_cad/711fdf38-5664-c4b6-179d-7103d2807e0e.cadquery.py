import cadquery as cq

# Primary dimensions (max 100 units = 10 cm)
handle_length = 80.0
base_radius = 15.0
shoulder_start = 30.0
shoulder_len = 10.0
shoulder_radius = 25.0
handle_radius = 20.0
pivot_hole_dia = 10.0
counterbore_dia = 14.0
counterbore_depth = 5.0
chamfer_len = 2.0
cut_depth = 8.0
cut_dia = 6.0
cut_z = 45.0

# Sketch profile in XZ plane (axisymmetric)
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(base_radius, 0)
    .lineTo(base_radius, shoulder_start)
    .threePointArc(
        (shoulder_radius, shoulder_start + shoulder_len / 2),
        (shoulder_radius, shoulder_start + shoulder_len)
    )
    .lineTo(handle_radius, handle_length)
    .lineTo(0, handle_length)
    .close()
)

# Revolve the profile to obtain solid body
body = profile.revolve()

# Central pivot hole
body = body.faces(">Z").workplane().hole(pivot_hole_dia)

# Counterbore on top surface
body = (
    body
    .faces(">Z")
    .workplane()
    .hole(counterbore_dia, depth=counterbore_depth)
)

# Chamfer top outer edge for safety
body = body.faces(">Z").edges().chamfer(chamfer_len)

# Side relief cut (partial cylindrical pocket) for ergonomics
relief = (
    cq.Workplane("XY")
    .center(handle_radius - cut_depth / 2, cut_z)
    .circle(cut_dia / 2)
    .extrude(cut_depth)
)
body = body.cut(relief)

result = body
