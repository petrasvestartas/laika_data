import cadquery as cq
import math

# Primary dimensions
base_length = 80.0
base_width = 60.0
base_thickness = 5.0
frame_outer_radius = 30.0
frame_inner_radius = 25.0
frame_height = 12.0
frame_chamfer = 0.5
mount_hole_diameter = 5.5
mount_hole_margin = 8.0
spoke_hole_diameter = 5.5
spoke_count = 6
spoke_radius = (frame_outer_radius + frame_inner_radius) / 2.0

# Compute spoke positions around the frame
spoke_positions = []
angle_step = 360 / spoke_count
for i in range(spoke_count):
    theta = math.radians(i * angle_step)
    spoke_positions.append((spoke_radius * math.cos(theta), spoke_radius * math.sin(theta)))

result = (
    cq.Workplane("XY")
    # Base plate
    .box(base_length, base_width, base_thickness, centered=(True, True, False))
    .edges("|Z")
    .fillet(1.0)
    # Raised circular outer cylinder (frame)
    .faces(">Z")
    .workplane()
    .circle(frame_outer_radius)
    .extrude(frame_height)
    # Cut inner cylinder to create hollow shell
    .faces(">Z[-1]")
    .workplane()
    .circle(frame_inner_radius)
    .cutBlind(-frame_height)
    # Chamfer the outer top edge of the frame
    .faces(">Z[-1]")
    .edges()
    .chamfer(frame_chamfer)
    # Mounting holes on base corners (through the base)
    .faces("<Z")
    .workplane()
    .pushPoints([
        ( base_length/2 - mount_hole_margin,  base_width/2 - mount_hole_margin),
        (-base_length/2 + mount_hole_margin,  base_width/2 - mount_hole_margin),
        ( base_length/2 - mount_hole_margin, -base_width/2 + mount_hole_margin),
        (-base_length/2 + mount_hole_margin, -base_width/2 + mount_hole_margin),
    ])
    .hole(mount_hole_diameter)
    # Spoke holes through the raised frame
    .faces(">Z[-1]")
    .workplane()
    .pushPoints(spoke_positions)
    .hole(spoke_hole_diameter)
)
