import cadquery as cq
BS = cq.selectors.BoxSelector

# Dimensions
outer_diameter = 80.0
outer_radius = outer_diameter / 2.0
wall_thickness = 10.0
inner_radius = outer_radius - wall_thickness
bushing_length = 80.0
rib_height = 5.0
rib_outer_radius = inner_radius + rib_height
rib_start_offset = 10.0
rib_end_offset = rib_start_offset + 20.0
groove_depth = 2.0
groove_width = 6.0
groove_center_from_top = 20.0
chamfer_size = 1.0
fillet_radius = 1.0
mount_hole_diameter = 6.0
mount_hole_radius_offset = 5.0
mount_hole_radius = outer_radius - mount_hole_radius_offset

# Outer solid body
outer_body = cq.Workplane("XY").cylinder(bushing_length, outer_radius)

# Core hollow (inner cylinder)
inner_cylinder = cq.Workplane("XY").cylinder(bushing_length, inner_radius)

# Initial hollowed body
result = outer_body.cut(inner_cylinder)

# Internal rib (boss) added inside the hollow
rib = (
    cq.Workplane("XY")
    .workplane(offset=rib_start_offset)
    .circle(rib_outer_radius)
    .extrude(rib_end_offset - rib_start_offset)
)
result = result.union(rib)

# Relief groove cut into inner wall
groove = (
    cq.Workplane("XY")
    .workplane(offset=bushing_length - groove_center_from_top - groove_width / 2)
    .circle(inner_radius - groove_depth)
    .extrude(groove_width)
)
result = result.cut(groove)

# Fillet inner bottom edge for safety
result = (
    result
    .faces("<Z")
    .edges()
    .fillet(fillet_radius)
)

# Chamfer outer top edge for mold release
result = (
    result
    .faces(">Z")
    .edges()
    .chamfer(chamfer_size)
)

# Add mounting holes on top face
result = (
    result
    .faces(">Z")
    .workplane()
    .polarArray(mount_hole_radius, 0, 360, 4)
    .hole(mount_hole_diameter)
)
