import cadquery as cq

# Parameters
base_length = 80.0
base_width = 60.0
flange_length = 30.0
material_thickness = 4.0
slot_width = 12.0
slot_length = 20.0
hole_diameter = 3.0
countersink_diameter = 5.5
countersink_angle = 82.0
hole_offset = 8.0
bend_radius = 2.0
rib_width = 8.0
rib_height = 2.0

result = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (base_length, 0),
        (base_length, base_width),
        (base_length + flange_length, base_width),
        (base_length + flange_length, 0),
    ])
    .close()
    .extrude(material_thickness)
    .edges("|Z")
    .fillet(bend_radius)
    .faces("+Z")
    .workplane()
    .center(base_length + flange_length / 2, base_width / 2)
    .rect(slot_width, slot_length)
    .cutBlind(-material_thickness)
    .faces("+Z")
    .workplane()
    .pushPoints([
        (hole_offset, hole_offset),
        (base_length - hole_offset, hole_offset),
        (hole_offset, base_width - hole_offset),
        (base_length - hole_offset, base_width - hole_offset),
    ])
    .cskHole(
        hole_diameter,
        countersink_diameter,
        countersink_angle,
        depth=material_thickness,
    )
    .faces("-Z")
    .workplane()
    .center(base_length / 2, base_width / 2)
    .rect(base_length - 2 * hole_offset, rib_width)
    .extrude(rib_height)
)
