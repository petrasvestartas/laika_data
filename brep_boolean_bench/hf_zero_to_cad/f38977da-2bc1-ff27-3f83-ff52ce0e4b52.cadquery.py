import cadquery as cq

outer_length = 80.0
outer_width = 50.0
outer_height = 20.0
wall_thickness = 1.5
inner_length = outer_length - 2 * wall_thickness
inner_width = outer_width - 2 * wall_thickness
inner_cut_height = outer_height - wall_thickness
cable_entry_width = 20.0
cable_entry_height = 10.0
cable_entry_depth = 5.0
rib_height = outer_height - 2 * wall_thickness
rib_width = 5.0
rib_thickness = 2.0
rib_spacing = 12.0
rib_count = 3
mount_hole_dia = 3.0
mount_hole_offset = 5.0
chamfer_size = 0.5

def compute_rib_points():
    start_x = - (outer_length / 2 - wall_thickness - rib_width / 2)
    pts = []
    for i in range(rib_count):
        x = start_x + i * rib_spacing
        pts.append((x, 0))
    return pts

rib_points = compute_rib_points()

mount_points = [
    (-outer_length/2 + mount_hole_offset, -outer_width/2 + mount_hole_offset),
    ( outer_length/2 - mount_hole_offset, -outer_width/2 + mount_hole_offset),
    ( outer_length/2 - mount_hole_offset,  outer_width/2 - mount_hole_offset),
    (-outer_length/2 + mount_hole_offset,  outer_width/2 - mount_hole_offset)
]

result = (
    cq.Workplane("XY")
    .box(outer_length, outer_width, outer_height, centered=(True, True, False))
    .faces(">Z")
    .workplane()
    .rect(inner_length, inner_width)
    .cutBlind(-inner_cut_height)
    .faces(">Y")
    .workplane()
    .rect(cable_entry_width, cable_entry_height)
    .cutBlind(-cable_entry_depth)
    .edges("|Z")
    .chamfer(chamfer_size)
    .pushPoints(rib_points)
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
    .union()
    .faces(">Z")
    .workplane()
    .pushPoints(mount_points)
    .hole(mount_hole_dia)
)
