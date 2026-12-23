import cadquery as cq

jaw_length = 80.0
jaw_height = 30.0
thickness = 10.0
lip_extension = 12.0
lip_inset = 10.0
pocket_width = 30.0
pocket_depth = 6.0
pocket_height = 8.0
hole_diameter = 5.0
hole_count = 4
edge_clearance = 5.0
fillet_radius = 2.0

base = cq.Workplane('XY').box(jaw_length, jaw_height, thickness)
lip_length = jaw_length - 2 * lip_inset
lip = (
    cq.Workplane('XY')
    .box(lip_length, lip_extension, thickness)
    .translate((0, jaw_height/2 + lip_extension/2, 0))
)
jaw = base.union(lip)

pocket = (
    jaw.faces('>Y')
    .workplane(centerOption='CenterOfMass')
    .rect(pocket_width, pocket_height)
    .cutBlind(-pocket_depth)
)

hole_spacing = (jaw_length - 2 * edge_clearance) / (hole_count - 1)
holes = (
    pocket.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(-jaw_length/2 + edge_clearance, 0)
    .rarray(hole_spacing, 0, hole_count, 1)
    .hole(hole_diameter)
)

result = (
    holes.edges('|Z')
    .fillet(fillet_radius)
)
