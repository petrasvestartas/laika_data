import cadquery as cq

outer_diameter = 80
wall_thickness = 4
height = 30
rib_count = 6
rib_width = 6
rib_height = 6
rib_thickness = 2
top_chamfer = 2
tap_diameter = 6
tap_depth = height - 5
top_relief_depth = 2
top_relief_radius = 20
lip_height = 2
lip_thickness = 1

outer_radius = outer_diameter / 2.0
inner_radius = outer_radius - wall_thickness

base = cq.Workplane('XY').circle(outer_radius).extrude(height)
cap = base.shell(-wall_thickness)

ribs = (cq.Workplane('XY')
    .polarArray(radius=outer_radius, count=rib_count, startAngle=0, angle=360)
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
)
cap = cap.union(ribs)

cap = (cap.faces('>Z')
    .workplane()
    .hole(tap_diameter, depth=tap_depth)
)

cap = cap.edges('>Z').chamfer(top_chamfer)

relief = (cq.Workplane('XY')
    .center(0, 0)
    .circle(top_relief_radius)
    .circle(top_relief_radius - 1)
    .extrude(-top_relief_depth)
)
cap = cap.cut(relief)

lip = (cq.Workplane('XY')
    .circle(outer_radius + lip_thickness)
    .circle(outer_radius)
    .extrude(lip_height)
)
cap = cap.union(lip)

result = cap