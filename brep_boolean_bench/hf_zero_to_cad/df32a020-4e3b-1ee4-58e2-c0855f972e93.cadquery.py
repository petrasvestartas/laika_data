import cadquery as cq

# parameters
outer_radius = 40.0
wall_thickness = 1.5
channel_length = 30.0
boss_radius = 8.0
boss_height = 10.0
screw_diameter = 3.2
chamfer_distance = 0.5

# compute vertex positions for screw holes (alternating edges => use all vertices for simplicity)
import math
vertex_points = []
for i in range(5):
    angle = math.radians(90) + i * 2 * math.pi / 5  # start at top
    x = outer_radius * math.cos(angle)
    y = outer_radius * math.sin(angle)
    vertex_points.append((x, y))

result = (
    cq.Workplane('XY')
    .polygon(5, outer_radius)
    .extrude(channel_length)
    .shell(-wall_thickness)
    # central boss
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .circle(boss_radius)
    .extrude(boss_height)
    # screw holes on top face at vertices
    .faces('>Z')
    .workplane()
    .pushPoints(vertex_points)
    .hole(screw_diameter)
    # chamfer outer edges
    .edges('|Z')
    .chamfer(chamfer_distance)
)
