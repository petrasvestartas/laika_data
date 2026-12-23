import cadquery as cq

length = 80.0
width = 30.0
height = 20.0
wall_thickness = 4.0
bore_dia = 12.0
bore_length = 60.0
slot_width = 8.0
slot_length = 20.0
slot_offset = (width/2) - wall_thickness - (slot_width/2)
chamfer_dist = 1.0
mount_hole_dia = 5.0
mount_hole_offset = 5.0
rib_width = 6.0
rib_height = 8.0
rib_cut_depth = 4.0
rib_spacing = 15.0

profile = cq.Sketch().rect(width, height).circle(bore_dia)
base = cq.Workplane("XY").placeSketch(profile).extrude(length)

bore = cq.Workplane("XY").center(0, 0).circle(bore_dia/2).extrude(bore_length)
base = base.cut(bore)

slot_sketch = cq.Sketch().rect(slot_length, slot_width)
base = base.faces(">X").workplane().center(0, slot_offset).placeSketch(slot_sketch).cutBlind(-wall_thickness)
base = base.faces("<X").workplane().center(0, -slot_offset).placeSketch(slot_sketch).cutBlind(-wall_thickness)

hole_positions = [
    (-width/2 + mount_hole_offset, -height/2 + mount_hole_offset),
    ( width/2 - mount_hole_offset, -height/2 + mount_hole_offset),
    ( width/2 - mount_hole_offset,  height/2 - mount_hole_offset),
    (-width/2 + mount_hole_offset,  height/2 - mount_hole_offset)
]
base = base.faces(">Z").workplane().pushPoints(hole_positions).hole(mount_hole_dia)

num_ribs = int((length - 10) // rib_spacing)
base = base.faces(">Z").workplane().rarray(rib_spacing, 0, num_ribs, 1).rect(rib_width, rib_height).cutBlind(-rib_cut_depth)

result = base.edges("|Z").chamfer(chamfer_dist)
