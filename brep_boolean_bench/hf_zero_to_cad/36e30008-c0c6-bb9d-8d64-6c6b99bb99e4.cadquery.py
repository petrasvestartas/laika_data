import cadquery as cq

base_width = 80.0
base_height = 40.0
base_thickness = 8.0
hole_diameter = 4.0
hole_offset_x = 20.0
hole_offset_y = 12.0
guide_thickness = 6.0
guide_height = 15.0
slot_margin = 5.0
slot_side_wall = 2.0
slot_depth = 3.0
fillet_radius = 0.5
rib_width = 4.0
rib_height = 2.0
rib_count = 3
rib_margin = 10.0
overlap = 0.5

base = cq.Workplane("XY").box(base_width, base_height, base_thickness)

hole_points = [
    (-base_width/2 + hole_offset_x, -base_height/2 + hole_offset_y),
    ( base_width/2 - hole_offset_x, -base_height/2 + hole_offset_y),
    (-base_width/2 + hole_offset_x,  base_height/2 - hole_offset_y),
    ( base_width/2 - hole_offset_x,  base_height/2 - hole_offset_y)
]
base = base.faces("<Z").workplane().pushPoints(hole_points).hole(hole_diameter)

rib_spacing = (base_width - 2 * rib_margin) / (rib_count - 1)
rib_positions = [ -base_width/2 + rib_margin + i * rib_spacing for i in range(rib_count) ]
for x in rib_positions:
    rib = cq.Workplane("XY").transformed(
        offset=(x, base_height/2 + guide_thickness/2, base_thickness/2)
    ).box(rib_width, guide_thickness, rib_height)
    base = base.union(rib)

guide_center_z = base_thickness/2 - overlap + guide_height/2

guide = cq.Workplane("XY").transformed(
    offset=(0, base_height/2 + guide_thickness/2, guide_center_z)
).box(base_width, guide_thickness, guide_height)

slot_length = base_width - 2 * slot_margin
slot_width = guide_thickness - 2 * slot_side_wall
slot_center_z = base_thickness/2 - overlap + guide_height - slot_depth/2
slot_cut = cq.Workplane("XY").transformed(
    offset=(0, base_height/2 + guide_thickness/2, slot_center_z)
).box(slot_length, slot_width, slot_depth)

guide = guide.cut(slot_cut)

guide = guide.edges("|Z").fillet(fillet_radius)

result = base.union(guide)
