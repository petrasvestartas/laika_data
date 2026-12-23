import cadquery as cq

plate_width = 80
plate_length = 100
base_thickness = 3
step_thickness = 6
step_width = 40
step_length = 60
hole_diameter = 5
tap_diameter = 4
tap_depth = step_thickness - 0.5
slot_width = 8
slot_length = step_length * 0.9
chamfer_size = 0.5
array_radius = 30
array_count = 6
circle_cut_radius = plate_width * 0.2

base = (
    cq.Workplane('XY')
    .rect(plate_width, plate_length)
    .extrude(base_thickness)
    .faces('>Z')
    .workplane()
    .circle(circle_cut_radius)
    .cutBlind(-base_thickness)
)

step = (
    cq.Workplane('XY')
    .rect(step_width, step_length)
    .extrude(step_thickness)
    .translate((0, 0, base_thickness))
)

plate = base.union(step)

plate = (
    plate
    .faces('>Z')
    .workplane()
    .polarArray(array_radius, 0, array_count, True)
    .hole(hole_diameter)
    .faces('>Z')
    .workplane()
    .polarArray(array_radius, 0, array_count, True)
    .cskHole(tap_diameter, tap_depth, 90)
)

plate = (
    plate
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(slot_length, slot_width)
    .cutBlind(-step_thickness)
)

plate = (
    plate
    .edges('|Z')
    .chamfer(chamfer_size)
)

result = plate