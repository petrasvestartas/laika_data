import cadquery as cq
from cadquery import Sketch

base_width = 70
base_height = 35
base_thickness = 4
wall_thickness = 1.5
chamfer_base = 0.6
grip_lower_width = 45
grip_lower_height = 20
grip_upper_width = 60
grip_upper_height = 30
grip_height = 28
fillet_radius = 1.2
hole_dia = 4
hole_spacing = 28

def first_solid(self):
    return self.newObject([self.findSolid()])

cq.Workplane.first_solid = first_solid

base = (
    cq.Workplane('XY')
    .rect(base_width, base_height)
    .extrude(base_thickness)
    .edges('>Z')
    .fillet(wall_thickness)
    .faces('<Z')
    .chamfer(chamfer_base)
)

s_lower = (
    Sketch()
    .rect(grip_lower_width, grip_lower_height)
    .vertices()
    .fillet(fillet_radius)
)

s_upper = (
    Sketch()
    .rect(grip_upper_width, grip_upper_height)
    .vertices()
    .fillet(fillet_radius)
    .moved(z=grip_height)
)

grip = (
    cq.Workplane('XY')
    .placeSketch(s_lower, s_upper)
    .loft(combine=True)
)

result = base.union(grip)

result = (
    result.faces('>Z')
    .workplane()
    .center(-hole_spacing/2, 0)
    .hole(hole_dia)
    .center(hole_spacing, 0)
    .hole(hole_dia)
)
