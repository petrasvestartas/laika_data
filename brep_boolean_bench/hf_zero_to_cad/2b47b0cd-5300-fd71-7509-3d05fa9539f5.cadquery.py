import cadquery as cq

hub_radius = 30
hub_thickness = 8
bracket_width = 12
bracket_thickness = 6
bracket_length = 25
hole_diameter = 3
chamfer_size = 0.5
pattern_count = 12
pocket_depth = 4
pocket_margin = 0.8

hub = (
    cq.Workplane("XY")
    .circle(hub_radius)
    .extrude(hub_thickness)
)

bracket = (
    cq.Workplane("YZ")
    .transformed(offset=(hub_radius, 0, hub_thickness / 2))
    .rect(bracket_width, bracket_thickness)
    .extrude(bracket_length)
)

bracket = (
    bracket.faces(">X").workplane()
    .hole(hole_diameter)
)

bracket = (
    bracket.faces(">X").workplane()
    .rect(bracket_width * pocket_margin, bracket_thickness * pocket_margin)
    .cutBlind(-pocket_depth)
)

bracket = (
    bracket.edges("|X")
    .chamfer(chamfer_size)
)

result = hub
for i in range(pattern_count):
    angle = i * 360.0 / pattern_count
    rotated = bracket.rotate((0, 0, 0), (0, 0, 1), angle)
    result = result.union(rotated)
