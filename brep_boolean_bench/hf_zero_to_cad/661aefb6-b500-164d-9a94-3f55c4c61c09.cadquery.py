import cadquery as cq

rim_thickness = 1.14
undercut_depth = 0.23
clip_outer_radius = 10.0
clip_inner_radius = clip_outer_radius - rim_thickness
clip_height = 15.0
snap_start_z = 8.0
snap_end_z = 10.0
central_hole_diameter = 5.0
chamfer_distance = 0.2
slot_width = 2.0
slot_height = 4.0
slot_depth = 0.6

profile = (
    cq.Workplane("XZ")
    .moveTo(clip_outer_radius, 0)
    .lineTo(clip_outer_radius, clip_height)
    .lineTo(clip_inner_radius, clip_height)
    .lineTo(clip_inner_radius, snap_end_z)
    .lineTo(clip_inner_radius - undercut_depth, snap_end_z)
    .lineTo(clip_inner_radius - undercut_depth, snap_start_z)
    .lineTo(clip_inner_radius, snap_start_z)
    .lineTo(clip_inner_radius, 0)
    .close()
    .wire()
)

result = (
    profile.revolve()
    .faces(">Z")
    .edges()
    .chamfer(chamfer_distance)
    .faces(">Z")
    .workplane()
    .hole(central_hole_diameter)
    .faces(">Z")
    .workplane()
    .rect(slot_width, slot_height)
    .cutBlind(slot_depth)
)
