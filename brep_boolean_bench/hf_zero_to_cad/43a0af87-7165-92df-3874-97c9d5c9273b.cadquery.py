import cadquery as cq

beam_length = 80.0
web_height = 40.0
flange_width = 30.0
thickness = 4.0
hole_diameter = 3.0
hole_spacing = 10.0
hole_offset = 5.0
hole_count = int((flange_width - 2 * hole_offset) // hole_spacing) + 1
chamfer_size = 0.5

pts = [
    (0, 0),
    (0, web_height),
    (flange_width, web_height),
    (flange_width, web_height - thickness),
    (thickness, web_height - thickness),
    (thickness, 0),
    (0, 0)
]

result = (
    cq.Workplane("front")
    .polyline(pts)
    .close()
    .extrude(beam_length)
    .faces(">Y")
    .workplane()
    .pushPoints([
        (hole_offset + i * hole_spacing, web_height - thickness / 2)
        for i in range(hole_count)
    ])
    .hole(hole_diameter)
    .faces(">Y")
    .edges()
    .chamfer(chamfer_size)
)
