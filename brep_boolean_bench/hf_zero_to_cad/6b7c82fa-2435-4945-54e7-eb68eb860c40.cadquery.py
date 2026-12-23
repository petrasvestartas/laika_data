import cadquery as cq

# Parameters
clip_length = 70.0
clip_width = 30.0
clip_thickness = 5.0
wall_thickness = 1.5
rib_width = 6.0
rib_height = 2.0
rib_length = 40.0
hole_diameter = 8.0
fillet_radius = 1.0
cutout_radius = 12.0
cutout_offset_y = clip_length/2 - cutout_radius + 2.0

# Base plate with outer fillet
base_plate = (
    cq.Workplane('XY')
    .rect(clip_width, clip_length)
    .extrude(clip_thickness)
    .edges('|Z')
    .fillet(fillet_radius)
)

# Semi-circular cutout for clip action
base_with_cutout = (
    base_plate
    .faces('>Z')
    .workplane()
    .center(0, cutout_offset_y)
    .circle(cutout_radius)
    .cutThruAll()
)

# Central rib on top face
rib = (
    cq.Workplane('XY')
    .center(0, 0)
    .rect(rib_width, rib_length)
    .extrude(rib_height)
    .translate((0, 0, clip_thickness/2 + rib_height/2))
)

# Through hole in the body
hole_feature = (
    base_with_cutout
    .faces('>Z')
    .workplane()
    .hole(hole_diameter)
)

# Final assembly
result = (
    base_with_cutout
    .union(rib)
    .cut(hole_feature)
)
