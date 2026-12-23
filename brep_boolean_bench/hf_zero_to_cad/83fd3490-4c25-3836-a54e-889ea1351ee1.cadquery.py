import cadquery as cq
import math

# Parameters
base_diameter = 80.0
base_thickness = 10.0
collar_extension = 15.0
collar_height = 12.0
shell_thickness = 2.0
hole_diameter = 5.0
hole_count = 6
hole_pitch_radius = (base_diameter / 2) - 5.0
chamfer_distance = 1.0

def create_base_disc():
    return (
        cq.Workplane('XY')
        .circle(base_diameter / 2)
        .extrude(base_thickness)
    )

def create_outer_collar():
    outer_radius = (base_diameter / 2) + collar_extension
    inner_radius = base_diameter / 2
    ring = (
        cq.Workplane('XY')
        .circle(outer_radius)
        .extrude(collar_height)
        .faces('>Z')
        .workplane()
        .circle(inner_radius)
        .cutBlind(collar_height)
    )
    return ring

base = create_base_disc()
collar = create_outer_collar()
solid = base.union(collar)
solid_shell = solid.shell(shell_thickness)
# bolt holes around perimeter on the top face of the base wall
hole_positions = [
    (hole_pitch_radius * math.cos(2 * math.pi * i / hole_count),
     hole_pitch_radius * math.sin(2 * math.pi * i / hole_count))
    for i in range(hole_count)
]
holes = (
    solid_shell
    .faces('>Z')
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)
# Chamfer the outer edge of the raised collar on the top surface
result = (
    holes
    .faces('>Z')
    .edges()
    .chamfer(chamfer_distance)
)
