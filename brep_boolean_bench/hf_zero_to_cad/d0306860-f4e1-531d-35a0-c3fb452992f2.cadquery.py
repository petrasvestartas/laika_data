import cadquery as cq
from types import SimpleNamespace as Measures

params = Measures(
    plate_width = 80.0,
    plate_depth = 60.0,
    plate_thickness = 5.0,
    chamfer_distance = 1.0,
    edge_fillet = 0.8,
    rib_count = 3,
    rib_width = 10.0,
    rib_height = 3.0,
    rib_thickness = 2.0,
    rib_spacing = 25.0,
    hole_1 = Measures(
        y_offset = 15.0,
        diameter = 4.0,
        cbore_diameter = 6.5,
        cbore_depth = 3.0
    ),
    hole_2 = Measures(
        y_offset = 45.0,
        diameter = 4.0,
        cbore_diameter = 6.5,
        cbore_depth = 3.0
    )
)

p = params

base = (
    cq.Workplane("XY")
    .box(p.plate_width, p.plate_depth, p.plate_thickness)
    .translate((0.5 * p.plate_width, 0, 0.5 * p.plate_thickness))
)

chamfed = base.faces(">Y").edges().chamfer(p.chamfer_distance)

filleted = chamfed.edges().fillet(p.edge_fillet)

rib_plane = filleted.faces("<Y").workplane()

rib_positions = []
start_x = (p.plate_width - ((p.rib_count - 1) * p.rib_spacing)) / 2.0
for i in range(p.rib_count):
    x = start_x + i * p.rib_spacing
    rib_positions.append((x, 0))

ribbed = (
    rib_plane.pushPoints(rib_positions)
    .rect(p.rib_width, p.rib_height)
    .extrude(-p.rib_thickness)
)

hole_plane = ribbed.faces(">Y").workplane()

hole_features = (
    hole_plane
    .pushPoints([(p.hole_1.y_offset, 0)])
    .cboreHole(p.hole_1.diameter, p.hole_1.cbore_diameter, p.hole_1.cbore_depth)
    .pushPoints([(p.hole_2.y_offset, 0)])
    .cboreHole(p.hole_2.diameter, p.hole_2.cbore_diameter, p.hole_2.cbore_depth)
)

result = hole_features
