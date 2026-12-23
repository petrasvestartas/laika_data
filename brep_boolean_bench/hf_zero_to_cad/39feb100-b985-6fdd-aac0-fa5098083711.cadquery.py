import cadquery as cq

# parameters
cap_height = 40.0
outer_radius = 30.0
apex_radius = 5.0
wall_thickness = 3.0
rib_thickness = 2.0
rib_spacing = 10.0
vent_width = 15.0
vent_height = 5.0
vent_depth = 2.0

# base conical solid
base_cone = cq.Solid.makeCone(outer_radius, apex_radius, cap_height)
solid_cone = cq.Workplane('XY').add(base_cone)
# shell to create interior cavity (negative thickness)
shell_cone = solid_cone.shell(-wall_thickness)

# internal ribbing as thin circular discs at intervals
rib_builder = cq.Workplane('XY')
for z in range(0, int(cap_height) + 1, int(rib_spacing)):
    outer_at_z = apex_radius + (outer_radius - apex_radius) * (1 - z / cap_height)
    inner_at_z = outer_at_z - wall_thickness
    if inner_at_z <= 0:
        continue
    rib = (
        cq.Workplane('XY')
        .center(0, 0)
        .workplane(offset=z)
        .circle(inner_at_z - rib_thickness / 2)
        .extrude(rib_thickness)
    )
    rib_builder = rib_builder.union(rib)

combined = shell_cone.union(rib_builder)
# vent slot on rear base (bottom face)
result = combined.faces('<Z').workplane().rect(vent_width, vent_height).cutBlind(-vent_depth)
