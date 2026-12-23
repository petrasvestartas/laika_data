import cadquery as cq

rail_length = 100.0
rail_width = 30.0
rail_height = 20.0
slot_width = 10.0
slot_depth = 8.0
slot_web_thickness = 4.0
slot_web_height = 6.0
hole_diameter = 5.0
countersink_diameter = 8.0
countersink_angle = 82.0
hole_spacing = 40.0
end_chamfer = 2.0

base = cq.Workplane("XY").rect(rail_width, rail_height).extrude(rail_length)

slot_top = cq.Workplane("XY").center(0, rail_height/2 - slot_depth/2).rect(slot_width, slot_depth).extrude(rail_length)
slot_web = cq.Workplane("XY").center(0, rail_height/2 - slot_depth - slot_web_height/2).rect(slot_web_thickness, slot_web_height).extrude(rail_length)
slot = slot_top.union(slot_web)
base = base.cut(slot)

hole_positions = [(-hole_spacing/2, 0), (hole_spacing/2, 0)]
for x, y in hole_positions:
    base = base.faces(">Z").workplane().center(x, y).cskHole(hole_diameter, countersink_diameter, countersink_angle)

base = base.faces("<X").edges().chamfer(end_chamfer)

result = base