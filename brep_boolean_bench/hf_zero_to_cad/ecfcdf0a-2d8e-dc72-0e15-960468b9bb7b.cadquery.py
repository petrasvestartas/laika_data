import cadquery as cq

width = 70.0
depth = 30.0
base_thickness = 5.0
rib_thickness = 2.0
rib_height = 3.0
blind_hole_diameter = 4.0
blind_hole_depth = 4.0
chamfer_distance = 0.5

base = (
    cq.Workplane('XY')
    .box(width, depth, base_thickness)
    .faces('>Z').workplane()
    .hole(blind_hole_diameter, blind_hole_depth)
)

outer = cq.Workplane('XY').box(width + 2 * rib_thickness, depth + 2 * rib_thickness, rib_height)
inner = cq.Workplane('XY').box(width, depth, rib_height)
rib = outer.cut(inner).translate((0, 0, base_thickness / 2 + rib_height / 2))

combined = base.combine(rib)
result = combined.edges('>Z').chamfer(chamfer_distance)
