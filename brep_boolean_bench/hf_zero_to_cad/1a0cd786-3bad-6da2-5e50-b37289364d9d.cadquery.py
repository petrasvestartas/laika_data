import cadquery as cq, math
base_height = 15.0
base_radius = 12.0
flange_width = 20.0
flange_length = 30.0
taper_angle_deg = 12.0
taper_angle = math.radians(taper_angle_deg)
central_hole_dia = 6.0
chamfer_size = 1.0
slot_width = 5.0
slot_depth = 10.0
slot_length = 20.0
rib_width = 6.0
rib_height = 8.0
rib_thick = 4.0
counterbore_dia = 12.0
counterbore_depth = 8.0
profile = (cq.Workplane('XZ')
    .moveTo(0,0)
    .lineTo(0, base_height)
    .lineTo(base_radius, base_height)
    .lineTo(base_radius + flange_width, base_height)
    .threePointArc((base_radius + flange_width + 5, base_height - 2),
                  (base_radius + flange_width + flange_length,
                   base_height - flange_length*math.tan(taper_angle)))
    .lineTo(0,0)
    .close())
result = profile.revolve()
result = result.faces('>Z').workplane().cboreHole(central_hole_dia, counterbore_dia, counterbore_depth)
rib = (cq.Workplane('XZ')
    .center(base_radius + flange_width/2, base_height/2)
    .rect(rib_thick, rib_height)
    .extrude(rib_width))
result = result.union(rib)
slot = (cq.Workplane('XZ')
    .center(base_radius + flange_width + flange_length/2,
            base_height - (flange_length/2)*math.tan(taper_angle))
    .rect(slot_depth, slot_width)
    .extrude(slot_length))
result = result.cut(slot)
