
import cadquery as cq

# Parameters (units: mm, 100 units = 10 cm)
outer_diameter = 80.0
hub_diameter = 30.0
hub_length = 20.0
first_rim_diameter = 70.0
first_rim_width = 8.0
second_rim_diameter = 80.0
second_rim_width = 8.0
flange_overhang = 2.0
flange_thickness = 2.0
keyway_width = 6.0
keyway_depth = 4.0
center_bore_diameter = 8.0
set_screw_diameter = 4.0
set_screw_depth = 5.0
groove_width = 20.0
groove_depth = 4.0
chamfer_distance = 1.0
wall_thickness = 5.0
rib_spacing_deg = 15.0
rib_width = 4.0
rib_height = hub_length - 2 * wall_thickness

# Derived dimensions
hub_radius = hub_diameter / 2.0
first_rim_radius = first_rim_diameter / 2.0
second_rim_radius = second_rim_diameter / 2.0
flange_radius = second_rim_radius + flange_overhang
total_height = hub_length + first_rim_width + second_rim_width
rib_count = int(360.0 / rib_spacing_deg)

# Base profile for revolve (XZ plane) – proper closed shape starting at axis
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(hub_radius, 0)
    .lineTo(hub_radius, hub_length)
    .lineTo(first_rim_radius, hub_length)
    .lineTo(first_rim_radius, hub_length + first_rim_width)
    .lineTo(second_rim_radius, hub_length + first_rim_width)
    .lineTo(second_rim_radius, hub_length + first_rim_width + second_rim_width)
    .lineTo(0, total_height)
    .close()
)

# Revolve to create pulley body
pulley = profile.revolve()

# Keyway cut (rectangular slot through hub)
keyway = (
    cq.Workplane("XY")
    .center(hub_radius - keyway_depth / 2.0, 0)
    .rect(keyway_depth, keyway_width)
    .extrude(hub_length)
)
pulley = pulley.cut(keyway)

# Center bore through entire part
pulley = pulley.faces("<Z").workplane().hole(center_bore_diameter)

# Set screw hole radially through hub side
set_screw = (
    cq.Workplane("YZ")
    .center(hub_radius - wall_thickness / 2.0, hub_length / 2.0)
    .circle(set_screw_diameter / 2.0)
    .extrude(set_screw_depth)
)
pulley = pulley.cut(set_screw)

# Belt groove on outer rim (cut into outer face)
pulley = (
    pulley.faces(">Z")
    .workplane()
    .center(0, total_height - second_rim_width / 2.0)
    .rect(groove_width, groove_depth)
    .cutBlind(groove_depth)
)

# Internal ribs on hub (circular pattern for strength)
rib_sketch = (
    cq.Workplane("XY")
    .center(hub_radius - wall_thickness, 0)
    .rect(rib_width, rib_height)
    .polarArray(rib_count, 0, 360, rib_count)
)
ribs = rib_sketch.extrude(wall_thickness)

pulley = pulley.union(ribs)

# Add outer flange disk for chamfered edge
flange = (
    cq.Workplane("XY")
    .center(0, total_height)
    .circle(flange_radius)
    .extrude(flange_thickness)
)

pulley = pulley.union(flange)

# Chamfer the top outer edge of the flange
pulley = pulley.faces(">Z").edges().chamfer(chamfer_distance)

result = pulley
