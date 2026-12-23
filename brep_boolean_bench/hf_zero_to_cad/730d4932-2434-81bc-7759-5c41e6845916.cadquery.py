import cadquery as cq

base_diameter = 60
base_radius = base_diameter / 2
base_height = 10
hole_diameter = 6
tap_clearance = 0.5
tapped_hole_diameter = hole_diameter - tap_clearance
rib_height = 10
rib_thickness = 5
chamfer_size = 2
mount_hole_diameter = 5
mount_hole_distance = base_radius - 15
mount_hole_count = 4

base = (
    cq.Workplane('XY')
    .circle(base_radius)
    .extrude(base_height)
)

rib = (
    cq.Workplane('XY')
    .circle(base_radius + rib_thickness)
    .circle(base_radius)
    .extrude(rib_height)
)

base_with_rib = base.union(rib)

base_with_hole = (
    base_with_rib.faces('>Z').workplane()
    .hole(tapped_hole_diameter)
)

mount_holes = (
    base_with_hole.faces('>Z').workplane()
    .polarArray(mount_hole_distance, 0, 360, mount_hole_count)
    .hole(mount_hole_diameter)
)

result = (
    mount_holes.faces('<Z').edges()
    .chamfer(chamfer_size)
)
