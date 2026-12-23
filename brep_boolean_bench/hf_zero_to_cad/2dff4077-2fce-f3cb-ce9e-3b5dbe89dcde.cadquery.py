import cadquery as cq

# Parameters
pulley_outer_diameter = 80.0
pulley_rim_thickness = 6.0
hub_diameter = 30.0
hub_length = 20.0
bore_diameter = 8.0
set_screw_diameter = 4.0
set_screw_offset = 5.0
keyway_width = 6.0
keyway_depth = 4.0
fillet_radius = 13.0
chamfer_distance = 1.0
groove_width = 12.0
groove_depth = 3.0

# Derived dimensions
pulley_outer_radius = pulley_outer_diameter / 2.0
hub_radius = hub_diameter / 2.0
set_screw_radius = set_screw_diameter / 2.0
total_length = hub_length + pulley_rim_thickness

# Base profile with filleted hub‑rim transition on XZ plane
base = (
    cq.Workplane("XZ")
    .moveTo(hub_radius, 0)
    .lineTo(hub_radius, hub_length)
    .radiusArc((pulley_outer_radius, hub_length), fillet_radius)
    .lineTo(pulley_outer_radius, hub_length + pulley_rim_thickness)
    .lineTo(hub_radius, hub_length + pulley_rim_thickness)
    .close()
    .revolve()
)

# Central bore through entire thickness
bore = (
    cq.Workplane("XY")
    .circle(bore_diameter/2)
    .extrude(total_length)
)
base = base.cut(bore)

# Set screw hole (cylinder through hub)
set_screw = (
    cq.Workplane("XY")
    .center(set_screw_offset, 0)
    .circle(set_screw_radius)
    .extrude(hub_length)
)
base = base.cut(set_screw)

# Keyway slot cut through hub side
keyway = (
    cq.Workplane("YZ", origin=(hub_radius - keyway_depth/2, 0, hub_length/2))
    .rect(keyway_width, hub_length)
    .extrude(keyway_depth)
)
base = base.cut(keyway)

# Chamfer outer rim edges for safety
base = base.edges().chamfer(chamfer_distance)

# V‑groove triangular profile extruded through rim thickness
v_groove = (
    cq.Workplane("YZ")
    .moveTo(0, 0)
    .lineTo(groove_width/2, -groove_depth)
    .lineTo(-groove_width/2, -groove_depth)
    .close()
    .extrude(pulley_rim_thickness)
    .translate((pulley_outer_radius - groove_depth/2, 0, hub_length))
)
# Two opposite grooves
base = base.cut(v_groove)
base = base.cut(v_groove.rotate((0, 0, 0), (0, 0, 1), 180))

result = base