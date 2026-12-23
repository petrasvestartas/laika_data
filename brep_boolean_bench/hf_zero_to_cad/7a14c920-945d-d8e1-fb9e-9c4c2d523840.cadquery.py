import cadquery as cq

arm_length = 70
arm_radius = 5
shoulder_radius = 12
shoulder_thickness = 8
fillet_radius = 1.5
wall_thickness = 1.2
hole_diameter = 4
hole_offset = 6

sketch = (
    cq.Sketch()
    .segment((0, 0), (0, arm_length - shoulder_thickness))
    .segment((0, arm_length - shoulder_thickness), (arm_radius, arm_length - shoulder_thickness))
    .segment((arm_radius, arm_length - shoulder_thickness), (arm_radius, arm_length))
    .segment((arm_radius, arm_length), (shoulder_radius, arm_length))
    .segment((shoulder_radius, arm_length), (shoulder_radius, arm_length + shoulder_thickness))
    .segment((shoulder_radius, arm_length + shoulder_thickness), (0, arm_length + shoulder_thickness))
    .close()
    .assemble()
)

result = (
    cq.Workplane('XZ')
    .placeSketch(sketch)
    .revolve(360)
    .edges().fillet(fillet_radius)
    .shell(wall_thickness)
    .faces(">Z")
    .workplane()
    .pushPoints([(-hole_offset, 0), (hole_offset, 0), (0, hole_offset)])
    .hole(hole_diameter)
)
