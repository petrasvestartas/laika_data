import cadquery as cq
from types import SimpleNamespace as Measures

params = Measures(
    head_diameter = 25.0,
    head_height = 10.0,
    shaft_diameter = 8.0,
    shaft_length = 40.0,
    knurl_depth = 0.8,
    knurl_width = 1.2,
    knurl_pitch = 2.5,
    knurl_height = 3.0,
    chamfer = 0.5,
    cbore_diameter = 6.0,
    cbore_depth = 2.0,
    hole_diameter = 3.0,
    hole_offset = 12.0
)

profile = (
    cq.Workplane("XZ")
    .lineTo(params.head_diameter/2, 0)
    .lineTo(params.head_diameter/2, params.head_height)
    .lineTo(params.shaft_diameter/2, params.head_height)
    .lineTo(params.shaft_diameter/2, params.head_height + params.shaft_length)
    .lineTo(0, params.head_height + params.shaft_length)
    .close()
)

pin = profile.revolve()

pin = pin.edges().chamfer(params.chamfer)

pin = (
    pin.faces(">Z").workplane(offset=-params.head_height/2)
    .cboreHole(params.hole_diameter, params.cbore_diameter, params.cbore_depth)
)

pin = (
    pin.faces("<Z").workplane(offset=-params.shaft_length/2)
    .hole(params.shaft_diameter - 1.0)
)

knurl_tooth = (
    cq.Workplane("XY")
    .center(params.shaft_diameter/2 + params.knurl_depth/4, 0)
    .box(params.knurl_depth, params.knurl_width, params.knurl_height)
    .translate((0, 0, params.head_height + (params.shaft_length - params.knurl_height)/2))
)

count = int(360/params.knurl_pitch)
knurl = knurl_tooth
for i in range(1, count):
    knurl = knurl.union(knurl_tooth.rotate((0,0,0), (0,0,1), i*params.knurl_pitch))

result = pin.union(knurl)
