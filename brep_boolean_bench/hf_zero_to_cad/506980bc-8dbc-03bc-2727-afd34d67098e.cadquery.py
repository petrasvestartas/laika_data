import cadquery as cq
import math
corner_length = 80.0
frame_width = 30.0
frame_thickness = 6.0
wall_thickness = 1.5
fillet_radius = 1.0
hole_diameter = 8.0
csk_diameter = hole_diameter * 1.5
countersink_angle = 60.0
outer_leg1 = cq.Workplane("XY").box(corner_length, frame_width, frame_thickness)
outer_leg2 = cq.Workplane("XY").box(frame_width, corner_length, frame_thickness)
outer = outer_leg1.union(outer_leg2)
inner_leg1 = cq.Workplane("XY").box(corner_length-2*wall_thickness, frame_width-2*wall_thickness, frame_thickness-2*wall_thickness)
inner_leg2 = cq.Workplane("XY").box(frame_width-2*wall_thickness, corner_length-2*wall_thickness, frame_thickness-2*wall_thickness)
inner = inner_leg1.union(inner_leg2)
thin_corner = outer.cut(inner)
filleted = thin_corner.edges().fillet(fillet_radius)
rib_profile = cq.Workplane("XY").polyline([
    (0, 0),
    (frame_width/2, 0),
    (0, frame_width/2),
    (0, 0)
]).close().extrude(frame_thickness)
rib = rib_profile.translate((-frame_width/2, -frame_width/2, 0))
with_rib = filleted.union(rib)
hole_offset = frame_width/2
hole_feat = (
    with_rib.faces(">X").workplane()
    .center(hole_offset, hole_offset)
    .cskHole(hole_diameter, csk_diameter, countersink_angle)
    .hole(hole_diameter, depth=frame_thickness)
)
result = hole_feat