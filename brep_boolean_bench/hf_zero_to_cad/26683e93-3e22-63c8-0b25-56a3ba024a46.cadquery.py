import cadquery as cq
lever_length = 80.0
lever_width = 25.0
lever_thickness = 10.0
grip_radius = 12.0
pivot_hole_diameter = 4.0
pivot_hole_offset = 12.0
split_gap = 1.2
chamfer_size = 0.5
finger_pocket_diameter = 6.0
finger_pocket_depth = 3.0
# Base block
lever = cq.Workplane("XY").box(lever_length, lever_width, lever_thickness, centered=(True, True, False))
# Grip protrusion: half-cylinder on top center
cyl = cq.Workplane("XY").center(0, 0).circle(grip_radius).extrude(lever_thickness)
half_box = cq.Workplane("YZ").box(grip_radius, lever_width, lever_thickness, centered=(False, True, False)).translate((-grip_radius/2, 0, 0))
grip = cyl.intersect(half_box)
lever = lever.union(grip)
# Partial split gap (does not cut through fully)
lever = lever.faces(">Z").workplane().center(0, 0).rect(split_gap, lever_width + 2).cutBlind(-lever_thickness*0.8)
# Pivot hole near one end
lever = lever.faces(">Z").workplane().center(-lever_length/2 + pivot_hole_offset, 0).hole(pivot_hole_diameter)
# Finger ergonomic pockets on each side of split
lever = lever.faces(">Z").workplane().center(-lever_length/3, lever_width/2 - finger_pocket_diameter/2).circle(finger_pocket_diameter/2).cutBlind(-finger_pocket_depth)
lever = lever.faces(">Z").workplane().center(-lever_length/3, -(lever_width/2 - finger_pocket_diameter/2)).circle(finger_pocket_diameter/2).cutBlind(-finger_pocket_depth)
# Chamfer edges
lever = lever.edges().chamfer(chamfer_size)
result = lever