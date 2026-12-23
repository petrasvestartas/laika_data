import cadquery as cq

# Primary dimensions (max 100 units)
base_width = 80.0
base_depth = 20.0
base_thickness = 4.0
base_corner_radius = 6.0
clip_arm_length = 30.0
clip_arm_height = 12.0
clip_wall_thickness = 2.0
pocket_width = 30.0
pocket_depth = 2.0
pocket_length = 15.0
rounded_edge_radius = 3.0
chamfer_distance = 1.0
mount_hole_diameter = 6.0
mount_hole_spacing = 40.0


def clip_arm_profile(wall_thickness, arm_height, arm_length, pocket_w, pocket_d, pocket_l, radius):
    p0 = (0, 0)
    p1 = (wall_thickness, 0)
    p2 = (wall_thickness, arm_height - radius)
    p3 = (wall_thickness + radius, arm_height)
    p4 = (wall_thickness + pocket_l, arm_height)
    p5 = (wall_thickness + pocket_l, arm_height - pocket_d)
    p6 = (wall_thickness + pocket_l + pocket_w, arm_height - pocket_d)
    p7 = (wall_thickness + pocket_l + pocket_w, arm_height)
    p8 = (wall_thickness + arm_length, arm_height - radius)
    p9 = (wall_thickness + arm_length, 0)
    return (
        cq.Workplane('XY')
        .polyline([p0, p1, p2, p3, p4, p5, p6, p7, p8, p9])
        .close()
    )

result = (
    cq.Workplane('XY')
    .rect(base_width, base_depth)
    .extrude(base_thickness)
    .edges('|Z')
    .fillet(base_corner_radius)
    .faces('>Z')
    .workplane()
    .center(-base_width/2 + clip_wall_thickness, 0)
    .union(
        clip_arm_profile(
            wall_thickness=clip_wall_thickness,
            arm_height=clip_arm_height,
            arm_length=clip_arm_length,
            pocket_w=pocket_width,
            pocket_d=pocket_depth,
            pocket_l=pocket_length,
            radius=rounded_edge_radius
        ).extrude(base_thickness)
    )
    .edges('>>X').chamfer(chamfer_distance)
    .faces('>Z').edges('>>X').fillet(rounded_edge_radius)
    .faces('>Z')
    .workplane()
    .center(-base_width/2 + clip_wall_thickness + pocket_length + pocket_width/2, 0)
    .rect(pocket_width, pocket_depth)
    .cutBlind(pocket_depth)
    .faces('<Z')
    .workplane()
    .center(-mount_hole_spacing/2, 0)
    .hole(mount_hole_diameter)
    .center(mount_hole_spacing, 0)
    .hole(mount_hole_diameter)
)
