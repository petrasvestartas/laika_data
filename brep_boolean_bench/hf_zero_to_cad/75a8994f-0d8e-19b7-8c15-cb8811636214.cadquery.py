import cadquery as cq

# Parameters
plate_length = 80.0
plate_width = 60.0
plate_thickness = 12.0
central_hole_diameter = 24.0
slot_length = 40.0
slot_width = 6.0
slot_spacing = 20.0
corner_hole_diameter = 8.0
corner_hole_offset = 10.0
counterbore_outer_radius = 5.0
counterbore_depth = 2.0
top_fillet_radius = 3.0
bottom_chamfer = 0.8
rib_height = 4.0
rib_width = 10.0
rib_length = 30.0

result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
    .edges("|Z").fillet(top_fillet_radius)
    .faces(">Z").workplane()
    .hole(central_hole_diameter)
    .faces(">Z").workplane()
    .pushPoints([(-slot_spacing/2, 0), (slot_spacing/2, 0)])
    .rect(slot_length, slot_width)
    .cutBlind(-plate_thickness)
    .faces(">Z").workplane()
    .rect(plate_length - 2*corner_hole_offset, plate_width - 2*corner_hole_offset, forConstruction=True)
    .vertices()
    .cboreHole(corner_hole_diameter/2, counterbore_outer_radius, counterbore_depth)
    .faces("<Z").chamfer(bottom_chamfer)
    .faces("<Z").workplane(centerOption="CenterOfMass")
    .rect(rib_length, rib_width)
    .extrude(rib_height)
)
