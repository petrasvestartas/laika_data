import cadquery as cq

# Parameters
plate_width = 100
plate_depth = 70
plate_thickness = 6
cutout_width = 50
cutout_depth = 30
chamfer_size = 0.8
slot_width = 5
slot_length_h = plate_width * 0.7
slot_length_v = plate_depth * 0.7
hole_pitch_x = 30
hole_pitch_y = 30
holes_nx = 3
holes_ny = 2
blind_hole_diameter = 8
blind_hole_depth = plate_thickness * 0.6
rib_width = 6
rib_height = plate_thickness * 0.5
rib_offset = 10

# Base plate with chamfered vertical edges
base = (
    cq.Workplane("XY")
    .box(plate_width, plate_depth, plate_thickness, centered=True)
    .edges('|Z')
    .chamfer(chamfer_size)
)

# Central rectangular cutout (through all thickness)
cutout = (
    base
    .faces('>Z')
    .workplane()
    .rect(cutout_width, cutout_depth)
    .cutThruAll()
)

# Intersecting slots on top surface
slots = (
    cutout
    .faces('>Z')
    .workplane()
    .slot2D(slot_length_h, slot_width, 0)
    .cutThruAll()
    .faces('>Z')
    .workplane()
    .slot2D(slot_length_v, slot_width, 90)
    .cutThruAll()
)

# Blind holes pattern plus central hole
holes = (
    slots
    .faces('>Z')
    .workplane()
    .rarray(hole_pitch_x, hole_pitch_y, holes_nx, holes_ny, center=True)
    .hole(blind_hole_diameter, blind_hole_depth)
    .center(0, 0)
    .hole(blind_hole_diameter, blind_hole_depth)
)

# Reinforcing ribs on four sides (bottom face)
ribs = (
    holes
    .faces('<Z')
    .workplane()
    .pushPoints([
        (-plate_width/2 + rib_offset, 0),
        (plate_width/2 - rib_offset, 0),
        (0, -plate_depth/2 + rib_offset),
        (0, plate_depth/2 - rib_offset)
    ])
    .rect(rib_width, plate_depth - 2 * rib_offset)
    .extrude(rib_height, combine=True)
)

result = ribs
