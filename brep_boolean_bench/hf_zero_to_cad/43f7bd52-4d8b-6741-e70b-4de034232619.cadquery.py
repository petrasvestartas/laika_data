import cadquery as cq

outer_base_diameter = 60.0
outer_top_diameter = 45.0
cap_height = 30.0
wall_thickness = 4.0
fillet_radius = 2.0
inner_bore_diameter = 20.0
lip_extra_diameter = 6.0
lip_height = 3.0
rib_count = 6
rib_width = 3.0
rib_height = 5.0
rib_offset = 1.0
side_hole_diameter = 8.0

outer = (
    cq.Workplane("XY")
    .circle(outer_base_diameter / 2)
    .workplane(offset=cap_height)
    .circle(outer_top_diameter / 2)
    .loft()
)

hollow = outer.shell(-wall_thickness)

filleted = hollow.edges().fillet(fillet_radius)

lip = (
    filleted.faces(">Z")
    .workplane()
    .circle((inner_bore_diameter / 2) + lip_extra_diameter / 2)
    .extrude(lip_height)
)

result = filleted.union(lip)

rib = (
    cq.Workplane("XY")
    .workplane(offset=cap_height / 2)
    .polarArray(radius=outer_base_diameter / 2 - wall_thickness - rib_offset, angle=360, count=rib_count, startAngle=0)
    .rect(rib_width, rib_height)
    .extrude(wall_thickness)
)

result = result.union(rib)

result = result.faces("<X").workplane().hole(side_hole_diameter)
