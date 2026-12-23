
import cadquery as cq

frame_length = 100.0
frame_width = 60.0
wall_thickness = 4.0
base_thickness = 8.0
step_width = 40.0
step_height = 12.0
step_offset = 10.0
slot_length = 20.0
slot_width = 6.0
mount_hole_dia = 5.0
mount_hole_offset = 6.0
pin_hole_dia = 5.0
pin_hole_depth = step_height - 2.0

base_profile = (
    cq.Sketch()
    .rect(frame_length, frame_width)
    .rect(frame_length - 2*wall_thickness, frame_width - 2*wall_thickness, mode='s')
)

base = (
    cq.Workplane("XY")
    .placeSketch(base_profile)
    .extrude(base_thickness)
)

base = (
    base
    .faces(">Z")
    .workplane(offset=-base_thickness/2)
    .center(-frame_length/2 + wall_thickness + slot_width/2, 0)
    .rect(slot_width, slot_length)
    .cutBlind(-base_thickness)
    .center(frame_length - 2*(wall_thickness + slot_width/2), 0)
    .rect(slot_width, slot_length)
    .cutBlind(-base_thickness)
)

step = (
    cq.Workplane("XY")
    .center(-frame_length/2 + step_offset + step_width/2, 0)
    .rect(step_width, frame_width - 2*wall_thickness)
    .extrude(step_height)
)

result = base.union(step)

result = (
    result
    .faces(">Z")
    .workplane(offset=step_height - pin_hole_depth/2)
    .center(-frame_length/2 + step_offset + step_width/2, 0)
    .hole(pin_hole_dia, depth=pin_hole_depth)
)

corner_offsets = [
    (-frame_length/2 + wall_thickness + mount_hole_offset, -frame_width/2 + wall_thickness + mount_hole_offset),
    ( frame_length/2 - wall_thickness - mount_hole_offset, -frame_width/2 + wall_thickness + mount_hole_offset),
    (-frame_length/2 + wall_thickness + mount_hole_offset,  frame_width/2 - wall_thickness - mount_hole_offset),
    ( frame_length/2 - wall_thickness - mount_hole_offset,  frame_width/2 - wall_thickness - mount_hole_offset),
]

for x_off, y_off in corner_offsets:
    result = (
        result
        .faces("<Z")
        .workplane()
        .center(x_off, y_off)
        .hole(mount_hole_dia)
    )
