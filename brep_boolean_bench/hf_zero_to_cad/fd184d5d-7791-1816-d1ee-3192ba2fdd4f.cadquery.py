import cadquery as cq

# Parameters
tube_length = 80.0
tube_width = 40.0
tube_height = 30.0
wall_thickness = 2.0
fillet_radius = 2.0
notch_width = 10.0
notch_depth = 5.0
hole_dia = 5.2
hole_pitch = (tube_length - 2 * wall_thickness) / 5
hole_offset = wall_thickness + hole_pitch

result = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(tube_width, 0)
    .lineTo(tube_width, tube_height)
    .lineTo(tube_width/2 + notch_width/2, tube_height)
    .lineTo(tube_width/2 + notch_width/2, tube_height - notch_depth)
    .lineTo(tube_width/2 - notch_width/2, tube_height - notch_depth)
    .lineTo(tube_width/2 - notch_width/2, tube_height)
    .lineTo(0, tube_height)
    .close()
    .extrude(tube_length)
    .shell(-wall_thickness, kind="intersection")
    .edges("|Z")
    .fillet(fillet_radius)
    .faces("<Y")
    .workplane()
    .pushPoints([(hole_offset + i*hole_pitch, tube_height/2) for i in range(4)])
    .hole(hole_dia)
)
