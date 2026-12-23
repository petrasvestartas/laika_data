import cadquery as cq

overall_width = 80
overall_depth = 60
overall_height = 30
wall_thickness = 3
rib_width = 8
rib_thickness = 2
rib_spacing = 12
rib_margin = 5
base_fillet_radius = 4
mount_hole_diameter = 5
mount_hole_offset_x = 20
mount_hole_offset_y = 15

inner_width = overall_width - 2 * wall_thickness
inner_depth = overall_depth - 2 * wall_thickness
rib_height = overall_height - 2 * wall_thickness

base = (
    cq.Workplane("XY")
    .rect(overall_width, overall_depth)
    .extrude(overall_height)
)

cavity = (
    cq.Workplane("XY")
    .rect(inner_width, inner_depth)
    .extrude(overall_height - wall_thickness)
    .translate((0, 0, wall_thickness))
)

hollow = base.cut(cavity)

rib_count = int((inner_width - 2 * rib_margin) // rib_spacing) + 1
x_positions = [(-inner_width/2 + rib_margin) + i * rib_spacing for i in range(rib_count)]

ribs = (
    cq.Workplane("XY", origin=(0, 0, wall_thickness))
    .pushPoints([(x, 0) for x in x_positions])
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
)

with_ribs = hollow.union(ribs)

base_fillet = with_ribs.faces("<Z").edges().fillet(base_fillet_radius)

mount_holes = (
    base_fillet.faces(">Z").workplane()
    .pushPoints([(-mount_hole_offset_x, -mount_hole_offset_y), (mount_hole_offset_x, -mount_hole_offset_y),
                 (-mount_hole_offset_x, mount_hole_offset_y), (mount_hole_offset_x, mount_hole_offset_y)])
    .hole(mount_hole_diameter)
)

result = mount_holes