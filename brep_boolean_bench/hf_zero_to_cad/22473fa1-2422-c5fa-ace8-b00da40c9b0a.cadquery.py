import cadquery as cq

# Parameters
base_width = 60.0
base_length = 40.0
base_thickness = 8.0
rib_height = 12.0
rib_width = 30.0
rib_offset_y = 5.0
hole_diameter = 7.0
hole_spacing_x = 30.0
hole_spacing_y = 20.0
chamfer_dist = 1.0
pocket_depth = 4.0
pocket_margin = 10.0
side_notch_depth = 4.0
side_notch_width = base_width - 10.0
side_notch_height = 6.0

# Base plate with notches and central pocket
base = (
    cq.Workplane("XY")
    .rect(base_width, base_length)
    .extrude(base_thickness)
    .faces(">Z")
    .workplane()
    .center(0, base_length/2 - side_notch_height/2)
    .rect(side_notch_width, side_notch_height)
    .cutBlind(-side_notch_depth)
    .center(0, -(base_length - side_notch_height))
    .rect(side_notch_width, side_notch_height)
    .cutBlind(-side_notch_depth)
    .faces(">Z")
    .workplane()
    .rect(base_width - 2*pocket_margin, base_length - 2*pocket_margin)
    .cutBlind(-pocket_depth)
)

# Central rib as separate solid, then union
rib = (
    cq.Workplane("XY")
    .rect(rib_width, base_length - 2*rib_offset_y)
    .extrude(rib_height)
    .translate((0, -rib_offset_y, base_thickness))
)

combined = base.union(rib)

# Pattern of four clearance holes on the top of the rib
result = (
    combined
    .faces(">Z")
    .workplane()
    .rect(hole_spacing_x, hole_spacing_y)
    .vertices()
    .hole(hole_diameter)
    .edges("<Z")
    .chamfer(chamfer_dist)
)
