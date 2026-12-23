import cadquery as cq
plate_length = 100.0
plate_width = 80.0
plate_thickness = 5.0
rib_height = 12.0
rib_width = 10.0
rib_thickness = 3.0
chamfer_size = 2.0
hole_diameter = 5.0
hole_edge_margin = 10.0
slot_length = 25.0
slot_width = 6.0
slot_offset = 15.0

base_plate = (
    cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

holes = (
    base_plate.faces('>Z')
    .workplane()
    .pushPoints([
        (hole_edge_margin, hole_edge_margin),
        (plate_length - hole_edge_margin, hole_edge_margin),
        (hole_edge_margin, plate_width - hole_edge_margin),
        (plate_length - hole_edge_margin, plate_width - hole_edge_margin)
    ])
    .hole(hole_diameter)
)

slot = (
    holes.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(plate_length/2 - slot_offset, 0)
    .rect(slot_length, slot_width)
    .cutBlind(-plate_thickness)
)

rib_profile = (
    cq.Sketch()
    .rect(rib_width, rib_thickness)
)

rib = (
    cq.Workplane('XZ')
    .center(0, plate_thickness)
    .placeSketch(rib_profile)
    .extrude(rib_height)
    .translate((0, plate_width/2, 0))
)

rib_with_chamfer = (
    rib.edges('|Z and >X')
    .chamfer(chamfer_size)
)

result = (
    slot.union(rib_with_chamfer)
)
