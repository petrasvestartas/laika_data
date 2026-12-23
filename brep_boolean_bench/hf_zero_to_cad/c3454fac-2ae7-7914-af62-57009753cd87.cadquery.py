import cadquery as cq

plate_length = 80
plate_width = 60
plate_thickness = 5
cutout_length = 50
cutout_width = 30
chamfer_size = 1
rib_height = 2
rib_thickness = 2
rib_offset = 5
hole_diameter = 4
csk_diameter = hole_diameter * 1.5
hole_margin = 10

base_plate = cq.Workplane('XY').rect(plate_length, plate_width).extrude(plate_thickness)

rib1 = cq.Workplane('XY').rect(plate_length - 2 * rib_offset, rib_thickness).extrude(rib_height).translate((0, 0, plate_thickness))
rib2 = cq.Workplane('XY').rect(rib_thickness, plate_width - 2 * rib_offset).extrude(rib_height).translate((0, 0, plate_thickness))
combined = base_plate.union(rib1).union(rib2)

cutout_sketch = cq.Sketch().rect(cutout_length, cutout_width).vertices().chamfer(chamfer_size)

result = (
    combined
    .faces('>Z')
    .workplane()
    .placeSketch(cutout_sketch)
    .cutBlind(-plate_thickness)
)

hole_positions = [
    (-plate_length / 2 + hole_margin, -plate_width / 2 + hole_margin),
    (plate_length / 2 - hole_margin, -plate_width / 2 + hole_margin),
    (-plate_length / 2 + hole_margin, plate_width / 2 - hole_margin),
    (plate_length / 2 - hole_margin, plate_width / 2 - hole_margin)
]

result = result.faces('>Z').workplane().pushPoints(hole_positions).cskHole(hole_diameter, csk_diameter, 82, 2)
