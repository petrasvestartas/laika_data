
import cadquery as cq

clip_total_length = 70.0
clip_outer_radius = 15.0
clip_wall_thickness = 2.0
clip_lip_height = 10.0
clip_lip_thickness = 3.0
snap_pocket_width = 5.0
snap_pocket_height = 6.0
snap_pocket_depth = 1.5
blind_hole_diameter = 3.0
blind_hole_depth = 1.2
edge_chamfer = 0.8

inner_radius = clip_outer_radius - clip_wall_thickness

profile = (
    cq.Workplane("XZ")
    .moveTo(clip_outer_radius, 0)
    .lineTo(clip_outer_radius, clip_total_length - clip_lip_height)
    .lineTo(clip_outer_radius + clip_lip_thickness, clip_total_length - clip_lip_height)
    .lineTo(clip_outer_radius + clip_lip_thickness, clip_total_length)
    .lineTo(inner_radius, clip_total_length)
    .lineTo(inner_radius, 0)
    .close()
)

solid = (
    profile
    .revolve(360)
    .edges("%Circle")
    .chamfer(edge_chamfer)
)

hole_z = clip_total_length * 0.45
blind_hole = (
    cq.Workplane("YZ")
    .transformed(offset=(clip_outer_radius, 0, 0))
    .center(0, hole_z)
    .circle(blind_hole_diameter / 2)
    .extrude(blind_hole_depth)
)

pocket_z = clip_total_length - (clip_lip_height / 2)
snap_pocket = (
    cq.Workplane("YZ")
    .transformed(offset=(inner_radius, 0, 0))
    .center(0, pocket_z)
    .rect(snap_pocket_width, snap_pocket_height)
    .extrude(-snap_pocket_depth)
)

result = solid.cut(blind_hole).cut(snap_pocket)
