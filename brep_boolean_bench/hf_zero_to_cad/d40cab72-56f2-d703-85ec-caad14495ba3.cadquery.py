import cadquery as cq

outer_radius = 45
hub_radius = 15
total_thickness = 30
wall_thickness = 2
rim_thickness_radial = outer_radius - hub_radius
cavity_radius = hub_radius - wall_thickness - 1
hole_diameter = 6
key_width = 8
key_depth = hub_radius - wall_thickness - 1
rib_radius = 2
rib_height = 5
rib_count = 6
vent_slot_width = 2
vent_count = 8

hub_cylinder = (
    cq.Workplane("XY")
    .cylinder(total_thickness, hub_radius)
)

rim_cylinder = (
    cq.Workplane("XY")
    .cylinder(total_thickness, outer_radius)
)

base_solid = hub_cylinder.union(rim_cylinder)

cavity_cut = (
    cq.Workplane("XY")
    .circle(cavity_radius)
    .extrude(total_thickness)
)

mounting_holes = (
    cq.Workplane("XY")
    .polarArray(outer_radius - rim_thickness_radial/2, count=4, startAngle=0, angle=360)
    .circle(hole_diameter/2)
    .extrude(total_thickness + 2)
)

key_slot = (
    cq.Workplane("XY")
    .center(key_depth/2, 0)
    .rect(key_depth, key_width)
    .extrude(total_thickness + 2)
)

vent_cut = (
    cq.Workplane("XZ")
    .polarArray(cavity_radius + wall_thickness/2, count=vent_count, startAngle=0, angle=360)
    .rect(wall_thickness, vent_slot_width)
    .extrude(total_thickness)
)

pre_rib = (
    base_solid
    .cut(cavity_cut)
    .cut(mounting_holes)
    .cut(key_slot)
    .cut(vent_cut)
)

rib_features = (
    cq.Workplane("XY")
    .polarArray(hub_radius - wall_thickness - 1, count=rib_count, startAngle=0, angle=360)
    .circle(rib_radius)
    .extrude(rib_height)
    .translate((0, 0, -total_thickness/2 + rib_height/2))
)

result = pre_rib.union(rib_features)
