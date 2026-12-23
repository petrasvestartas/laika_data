
import cadquery as cq

# Parameters
channel_side = 80.0
channel_length = 100.0
wall_thickness = 1.5
boss_side = 30.0
boss_height = 8.0
hole_diameter = 4.0
hole_offset = 12.0
chamfer_size = 0.8
boss_fillet = 1.0

# Base solid: square tube
result = (
    cq.Workplane("XY")
    .center(-channel_side/2, -channel_side/2)
    .lineTo(channel_side, 0)
    .lineTo(0, channel_side)
    .lineTo(-channel_side, 0)
    .close()
    .extrude(channel_length)
    .edges("<Z or >Z")
    .chamfer(chamfer_size)
    .shell(-wall_thickness)
)

# Add central boss on one face (choose +X face)
result = (
    result
    .faces(">X")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(boss_side, boss_side)
    .extrude(boss_height)
    .edges("<<Z")
    .fillet(boss_fillet)
)

# Add five screw holes in plus layout on boss face (top of boss)
# Create a workplane on top of boss
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter)
    .center(hole_offset, 0)
    .hole(hole_diameter)
    .center(-hole_offset*2, 0)
    .hole(hole_diameter)
    .center(hole_offset, hole_offset)
    .hole(hole_diameter)
    .center(0, -hole_offset*2)
    .hole(hole_diameter)
)
