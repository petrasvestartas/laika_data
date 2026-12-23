import cadquery as cq

plate_length = 80.0
plate_width = 60.0
plate_thickness = 5.0
rib_height = 3.0
rib_flat_to_flat = 30.0
hole_diameter = 6.0
hole_ring_radius = 20.0
chamfer_distance = 0.8
reinf_rib_offset = 10.0
countersink_diameter = 10.0
countersink_depth = 2.0
top_rib_width = 5.0
top_rib_overhang = 30.0
boss_radius = 8.0
boss_height = 3.0
pocket_margin = 10.0
pocket_depth = 2.0

base_plate = (
    cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

hex_rib = (
    cq.Workplane('XY')
    .polygon(6, rib_flat_to_flat)
    .extrude(rib_height)
)

rib1 = (
    cq.Workplane('XY')
    .rect(plate_length - 2 * reinf_rib_offset, 6)
    .extrude(plate_thickness)
)

rib2 = (
    cq.Workplane('XY')
    .rect(6, plate_width - 2 * reinf_rib_offset)
    .extrude(plate_thickness)
)

reinf_ribs = rib1.union(rib2)

combined = base_plate.union(hex_rib).union(reinf_ribs)

top_face = combined.faces('>Z')
bottom_face = combined.faces('<Z')

top_rib = (
    top_face.workplane()
    .rect(plate_length - top_rib_overhang, top_rib_width)
    .extrude(2)
)

boss = (
    top_face.workplane()
    .center(0, 0)
    .circle(boss_radius)
    .extrude(boss_height)
)

pocket = (
    bottom_face.workplane()
    .rect(plate_length - 2 * pocket_margin, plate_width - 2 * pocket_margin)
    .cutBlind(-pocket_depth)
)

with_features = combined.cut(pocket).union(top_rib).union(boss)

chamfered = with_features.edges('|Z').chamfer(chamfer_distance)

result = (
    chamfered
    .faces('>Z').workplane()
    .hole(countersink_diameter, depth=countersink_depth)
    .faces('>Z').workplane()
    .polarArray(hole_ring_radius, 0, 360, 6)
    .hole(hole_diameter)
)
