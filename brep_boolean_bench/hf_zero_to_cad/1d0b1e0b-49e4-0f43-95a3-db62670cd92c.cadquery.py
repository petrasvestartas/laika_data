import cadquery as cq
plate_length = 80
plate_width = 50
base_thickness = 5
boss_diameter = 20
boss_height = 12
sensor_hole_diameter = 8
mounting_hole_diameter = 5
mounting_offset = 10
rib_width = 6
rib_height = 3
chamfer_size = 1
half_len = plate_length/2
half_wid = plate_width/2
base_profile = cq.Sketch().rect(plate_length, plate_width).circle(boss_diameter)
base = cq.Workplane('XY').placeSketch(base_profile).extrude(base_thickness)
# boss extrusion on top of base
boss = cq.Workplane('XY').center(0,0).circle(boss_diameter/2).extrude(boss_height)
body = base.union(boss)
# sensor through-hole in boss
body = body.faces('>Z').workplane().hole(sensor_hole_diameter)
# mounting holes at corners
points = [
    (-half_len+mounting_offset, -half_wid+mounting_offset),
    ( half_len-mounting_offset, -half_wid+mounting_offset),
    ( half_len-mounting_offset,  half_wid-mounting_offset),
    (-half_len+mounting_offset,  half_wid-mounting_offset)
]
body = body.faces('>Z').workplane().pushPoints(points).hole(mounting_hole_diameter)
# chamfer outer edges of the main body (excluding ribs)
body = body.edges().chamfer(chamfer_size)
# ribs on top surface
rib1 = (cq.Workplane('XY')
        .center(0, plate_width/4)
        .rect(rib_width, plate_length-2*mounting_offset)
        .extrude(rib_height))
rib2 = (cq.Workplane('XY')
        .center(0, -plate_width/4)
        .rect(rib_width, plate_length-2*mounting_offset)
        .extrude(rib_height))
result = body.union(rib1).union(rib2)
