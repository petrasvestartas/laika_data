import cadquery as cq

plate_length = 80.0
plate_width = 60.0
plate_thickness = 8.0
rib_height = 4.0
rib_width = 5.0
small_hole_diameter = 6.0
counterbore_diameter = 12.0
counterbore_depth = 3.0
fillet_radius = 1.0
chamfer_distance = 0.5

base = cq.Workplane('XY').rect(plate_length, plate_width).extrude(plate_thickness)

rib_outer = cq.Workplane('XY').rect(plate_length, plate_width).extrude(rib_height)
rib_inner = (
    cq.Workplane('XY')
    .rect(plate_length - 2 * rib_width, plate_width - 2 * rib_width)
    .extrude(rib_height)
)
rib = rib_outer.cut(rib_inner).translate((0, 0, plate_thickness))

result = (
    base.union(rib)
    .faces('>Z')
    .workplane()
    .hole(small_hole_diameter, depth=plate_thickness)
    .hole(counterbore_diameter, depth=counterbore_depth)
    .edges('>Z')
    .fillet(fillet_radius)
    .edges('<<Z')
    .chamfer(chamfer_distance)
)
