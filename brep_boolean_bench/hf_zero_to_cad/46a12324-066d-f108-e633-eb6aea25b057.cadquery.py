import cadquery as cq

outer_width = 80.0
outer_height = 40.0
depth = 30.0
wall_thickness = 1.0
chamfer_size = 0.5
hole_diameter = 3.0
hole_count = 5
hole_margin = 5.0
inner_width = outer_width - 2 * wall_thickness
hole_spacing = (inner_width - 2 * hole_margin) / (hole_count - 1)

result = (
    cq.Workplane("XY")
    .rect(outer_width, outer_height)
    .extrude(depth)
    .edges("|Z")
    .chamfer(chamfer_size)
    .faces(">Z")
    .workplane()
    .center(0, -wall_thickness / 2)
    .rect(inner_width, outer_height - wall_thickness)
    .cutBlind(-depth)
    .faces("<Z")
    .workplane()
    .center(-inner_width / 2 + hole_margin, 0)
    .rarray(hole_spacing, 0, hole_count, 1)
    .hole(hole_diameter)
)
