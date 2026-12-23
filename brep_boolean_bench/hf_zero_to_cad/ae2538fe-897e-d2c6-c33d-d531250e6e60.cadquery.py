import cadquery as cq
import math
outer_radius = 30.0
inner_radius = 25.0
height = 40.0
wave_amplitude = 1.5
num_waves = 6
chamfer_size = 0.8
hole_diameter = 10.0
relief_radius = 20.0
relief_depth = 2.0
step = height / (num_waves * 2)
points = []
points.append((outer_radius, 0))
points.append((outer_radius, height))
points.append((inner_radius, height))
for i in range(1, num_waves * 2 + 1):
    y = height - i * step
    radius_offset = wave_amplitude * math.sin(math.pi * i / (num_waves * 2))
    r = inner_radius + radius_offset
    points.append((r, y))
profile = (cq.Workplane("XZ")
           .polyline(points)
           .close())
result = profile.revolve()
result = (result
          .faces('>Z')
          .workplane()
          .hole(hole_diameter))
result = (result
          .faces('>Z')
          .edges()
          .chamfer(chamfer_size))
result = (result
          .faces('<Z')
          .workplane()
          .circle(relief_radius)
          .cutBlind(relief_depth))