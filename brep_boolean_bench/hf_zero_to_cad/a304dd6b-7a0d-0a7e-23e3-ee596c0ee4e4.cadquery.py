import cadquery as cq

# Parameters
block_length = 80.0
block_width = 50.0
block_thickness = 15.0
taper_height = 20.0
taper_ratio = 0.6  # top width relative to base width
central_bore_diameter = 20.0
bearing_seat_diameter = 30.0
bearing_seat_depth = 5.0
mounting_hole_diameter = 8.0
mounting_hole_offset = 10.0
chamfer_dist = 1.0
rib_thickness = 4.0
rib_height = 10.0
rib_spacing = 20.0
pocket_width = 20.0
pocket_depth = 5.0
slot_width = 6.0
slot_length = 25.0
slot_offset = 12.0

# Base block with chamfered vertical edges
base = (cq.Workplane('XY')
    .rect(block_width, block_length)
    .extrude(block_thickness)
    .edges('|Z')
    .chamfer(chamfer_dist)
)

# Ribs on top face (unioned)
rib_count = int((block_length - 2 * mounting_hole_offset) // rib_spacing) + 1
rib_union = cq.Workplane('XY')
for i in range(rib_count):
    y_pos = -block_length/2 + mounting_hole_offset + i * rib_spacing
    rib = (cq.Workplane('XY')
        .center(0, y_pos)
        .rect(rib_thickness, block_width - 2*mounting_hole_offset)
        .extrude(rib_height)
        .translate((0, 0, block_thickness))
    )
    rib_union = rib_union.union(rib)
base = base.union(rib_union)

# Tapered extrusion on top (unioned)
taper = (cq.Workplane('XY')
    .rect(block_width, block_length)
    .extrude(taper_height, taper=taper_ratio)
    .translate((0, 0, block_thickness))
)
base = base.union(taper)

# Central through bore (cut)
base = (base
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .hole(central_bore_diameter)
)

# Bearing seat cut (partial depth)
base = (base
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .hole(bearing_seat_diameter, depth=bearing_seat_depth)
)

# Mounting holes pattern (cut through)
hole_positions = [
    (block_width/2 - mounting_hole_offset, block_length/2 - mounting_hole_offset),
    (-block_width/2 + mounting_hole_offset, block_length/2 - mounting_hole_offset),
    (-block_width/2 + mounting_hole_offset, -block_length/2 + mounting_hole_offset),
    (block_width/2 - mounting_hole_offset, -block_length/2 + mounting_hole_offset),
]
base = (base
    .faces('>Z')
    .workplane()
    .pushPoints(hole_positions)
    .hole(mounting_hole_diameter)
)

# Bottom pocket for weight reduction (cut)
base = (base
    .faces('<Z')
    .workplane()
    .center(0, 0)
    .rect(pocket_width, block_length - 2*mounting_hole_offset)
    .cutBlind(pocket_depth)
)

# Side slot for lubrication access (through all)
base = (base
    .faces('>Y')
    .workplane()
    .center(0, slot_offset)
    .rect(slot_width, slot_length)
    .cutThruAll()
)

result = base
