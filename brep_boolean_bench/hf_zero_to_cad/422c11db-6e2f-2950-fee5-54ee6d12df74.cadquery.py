import cadquery as cq

# define parameters
width = 70.0
thickness = 12.0
height = 30.0
slot_width = 12.0
slot_depth = 20.0
fillet_radius = 3.0
hole_diameter = 6.0
countersink_diameter = 10.0
countersink_angle = 45.0
hole_spacing_x = 20.0
hole_spacing_y = 10.0
num_holes_x = 3
num_holes_y = 2

# base extrude from composite sketch: rectangular outer shape with central slot cutout
result = (
    cq.Workplane('XY')
    # outer rectangle
    .rect(width, height)
    # cut slot in middle using a rectangular cut on same workplane before extrude? We'll create profile with slot cutout using a compound shape
    .extrude(thickness)
    # add central slot: cut through thickness
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .rect(slot_width, slot_depth)
    .cutBlind(-thickness)
    # fillet side edges (vertical edges along Y?) fillet on two side faces
    .edges('<<Y')
    .fillet(fillet_radius)
    # countersunk holes pattern on top face
    .faces('>Z')
    .workplane()
    .rect((num_holes_x-1)*hole_spacing_x, (num_holes_y-1)*hole_spacing_y)
    .vertices()
    .cskHole(hole_diameter, countersink_diameter, countersink_angle)
)
