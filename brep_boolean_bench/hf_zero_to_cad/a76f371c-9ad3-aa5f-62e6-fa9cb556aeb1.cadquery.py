import cadquery as cq

part_length = 80.0
base_width = 30.0
base_height = 15.0
barb_thickness = 5.0
barb_height = 25.0
spline_points = [(base_width-5, base_height+5), (base_width-2, base_height+12), (base_width-1, base_height+20)]
clearance_dia = 8.0
counterbore_dia = 12.0
counterbore_depth = 4.0
slot_width = 6.0
slot_depth = 4.0
rib_height = 4.0
rib_width = base_width - 10.0
rib_depth = base_height - 5.0
tab_width = 12.0
tab_length = 8.0
tab_thickness = 4.0

wp = cq.Workplane('XY')
profile = (
    wp
    .lineTo(base_width, 0)
    .lineTo(base_width, base_height)
    .lineTo(base_width - barb_thickness, base_height)
    .spline(spline_points)
    .lineTo(0, barb_height)
    .lineTo(0, 0)
    .close()
)
solid = profile.extrude(part_length)
solid = solid.faces('>Z').first().workplane().cskHole(counterbore_dia, clearance_dia, counterbore_depth)
solid = (
    solid
    .faces('<X').first()
    .workplane()
    .center(part_length/2, base_height/2)
    .rect(slot_width, slot_depth)
    .cutThruAll()
)
rib = (
    solid
    .faces('>Z').first()
    .workplane()
    .center(0, 0)
    .rect(rib_width, rib_depth)
    .extrude(rib_height)
)
solid = solid.union(rib)
tab = (
    solid
    .faces('>Z').first()
    .workplane()
    .center(base_width/2 - tab_width/2, base_height/2 - tab_length/2)
    .rect(tab_width, tab_length)
    .extrude(tab_thickness)
)
solid = solid.union(tab)
result = solid