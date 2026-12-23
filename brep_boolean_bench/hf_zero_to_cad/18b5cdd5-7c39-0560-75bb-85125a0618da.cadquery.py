import cadquery as cq

# Parametric dimensions
body_length = 80.0
base_radius = 35.0
main_radius = 30.0
neck_radius = 20.0
flange_thickness = 5.0
shoulder_length = 10.0
neck_length = 30.0
wall_thickness = 4.0
helix_pitch = 10.0
groove_width = 2.0
purge_port_diameter = 8.0
purge_port_offset_z = 15.0
chamfer_size = 1.0

# Outer valve body profile (XZ plane) and revolve
outer_profile = (
    cq.Workplane("XZ")
    .lineTo(base_radius, 0)  # base flange outer edge
    .lineTo(base_radius, flange_thickness)  # up flange thickness
    .lineTo(main_radius, flange_thickness)  # step inward
    .lineTo(main_radius, flange_thickness + shoulder_length)  # shoulder up
    .lineTo(neck_radius, flange_thickness + shoulder_length + neck_length)  # neck step inward
    .lineTo(neck_radius, body_length)  # up to top
    .lineTo(0, body_length)  # back to axis
    .close()
)
valve_body = outer_profile.revolve()

# Create internal hollow using a cylinder (inner radius based on main section)
inner_radius = main_radius - wall_thickness
inner_cylinder = cq.Workplane("XY").circle(inner_radius).extrude(body_length)
valve_body = valve_body.cut(inner_cylinder)

# Helical mixing groove
# Center radius for the groove path
groove_center_radius = inner_radius + groove_width/2.0
# Helix path wire
helix_wire = cq.Wire.makeHelix(pitch=helix_pitch, height=body_length - flange_thickness, radius=groove_center_radius)
# Groove cross‑section profile (centered on the helix path)
groove_profile = (
    cq.Workplane()
    .center(groove_center_radius, 0)
    .rect(groove_width, wall_thickness)
)
# Sweep the profile along the helix to form the groove solid
groove = groove_profile.sweep(helix_wire, isFrenet=True)
# Cut the groove from the valve body
valve_body = valve_body.cut(groove)

# Purge port (side drilled hole)
purge_port_z = body_length - flange_thickness - purge_port_offset_z
purge_cyl = (
    cq.Workplane("YZ")
    .center(0, purge_port_z)
    .circle(purge_port_diameter/2.0)
    .extrude(wall_thickness + 2.0)
    .translate((main_radius - wall_thickness/2.0, 0, 0))
)
valve_body = valve_body.cut(purge_cyl)

# Chamfer on top outer rim for safety
valve_body = valve_body.edges(">Z").chamfer(chamfer_size)

result = valve_body