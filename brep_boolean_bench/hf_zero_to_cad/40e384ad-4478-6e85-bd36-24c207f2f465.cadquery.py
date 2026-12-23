import cadquery as cq

outer_width = 70.0
outer_height = 30.0
length = 100.0
wall_thickness = 4.0
interior_fillet_radius = 2.0
chamfer_distance = 1.0
hole_diameter = 5.0
hole_spacing = 20.0
rib_height = 6.0
rib_width = 10.0
rib_spacing = 25.0

inner_width = outer_width - 2 * wall_thickness
inner_height = outer_height - 2 * wall_thickness

outer = cq.Workplane('XY').rect(outer_width, outer_height).extrude(length)
inner = cq.Workplane('XY').rect(inner_width, inner_height).extrude(length)
base = outer.cut(inner)
base = base.edges("|Z").fillet(interior_fillet_radius)
base = base.edges("|X or |Y").chamfer(chamfer_distance)
num_holes = int((outer_width - 2 * wall_thickness) // hole_spacing)
offset_x = -(outer_width / 2 - wall_thickness - hole_spacing / 2)
points = [(offset_x + i * hole_spacing, 0) for i in range(num_holes)]
base = base.faces('>Z').workplane().pushPoints(points).hole(hole_diameter)
left_ribs = (
    base.faces('<X')
    .workplane()
    .rect(rib_width, rib_height)
    .extrude(length)
)
right_ribs = (
    base.faces('>X')
    .workplane()
    .rect(rib_width, rib_height)
    .extrude(length)
)
result = base.union(left_ribs).union(right_ribs)
