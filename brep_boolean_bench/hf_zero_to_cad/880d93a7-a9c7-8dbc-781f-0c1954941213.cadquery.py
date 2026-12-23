import cadquery as cq

# Dimensions (max 100 units scale)
chute_length = 80.0
chute_width = 50.0
chute_height = 30.0
wall_thickness = 3.0
chamfer_size = 1.0
clearance_radius = 6.0
slot_length = 20.0
slot_width = 8.0
rib_width = 12.0
rib_height = 4.0
rib_depth = 3.0

# Base solid with outer chamfer
base = (
    cq.Workplane("XY")
    .box(chute_length, chute_width, chute_height, centered=(True, True, False))
    .edges("|Z")
    .chamfer(chamfer_size)
)

# Inner cut to create hollow channel
inner_cut = (
    cq.Workplane("XY")
    .box(chute_length - 2 * wall_thickness,
         chute_width - 2 * wall_thickness,
         chute_height - wall_thickness,
         centered=(True, True, False))
    .translate((0, 0, wall_thickness))
)

result = base.cut(inner_cut)

# Central clearance hole through length (X axis)
clearance_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .cylinder(clearance_radius, chute_length)
    .rotate((0, 0, 0), (0, 1, 0), 90)
    .translate((0, 0, chute_height / 2))
)
result = result.cut(clearance_cyl)

# Dual mirrored slots on side walls (Y faces)
result = (
    result
    .faces(">Y")
    .workplane()
    .center(0, 0)
    .rect(slot_length, slot_width)
    .cutBlind(-wall_thickness)
)
result = (
    result
    .faces("<Y")
    .workplane()
    .center(0, 0)
    .rect(slot_length, slot_width)
    .cutBlind(-wall_thickness)
)

# External reinforcement rib on bottom outer face
rib = (
    cq.Workplane("XY")
    .rect(rib_width, rib_depth)
    .extrude(rib_height)
)
result = result.union(rib)
