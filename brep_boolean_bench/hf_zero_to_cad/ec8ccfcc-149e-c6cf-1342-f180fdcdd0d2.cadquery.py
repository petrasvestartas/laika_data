import cadquery as cq

plate_width = 80.0
plate_height = 80.0
plate_thickness = 6.0
flange_length = 30.0
flange_width = 20.0
gusset_width = 15.0
octagon_diameter = 30.0
hole_diameter = 5.0
countersink_diameter = 8.0
hole_spacing = 15.0
chamfer_dim = 0.8

base = cq.Workplane("XY").box(plate_width, plate_height, plate_thickness)
flange_east = cq.Workplane("XY").box(flange_length, flange_width, plate_thickness).translate(((plate_width/2)+(flange_length/2), 0, 0))
flange_west = cq.Workplane("XY").box(flange_length, flange_width, plate_thickness).translate((-(plate_width/2)-(flange_length/2), 0, 0))
flange_north = cq.Workplane("XY").box(flange_width, flange_length, plate_thickness).translate((0, (plate_height/2)+(flange_length/2), 0))
flange_south = cq.Workplane("XY").box(flange_width, flange_length, plate_thickness).translate((0, -(plate_height/2)-(flange_length/2), 0))

def gusset(x_sign, y_sign):
    pts = [
        ((plate_width/2)*x_sign, (plate_height/2 - gusset_width)*y_sign),
        ((plate_width/2 - gusset_width)*x_sign, (plate_height/2)*y_sign),
        ((plate_width/2)*x_sign, (plate_height/2)*y_sign)
    ]
    return cq.Workplane("XY").polyline(pts).close().extrude(plate_thickness)

gusset_ne = gusset(1, 1)

gusset_nw = gusset(-1, 1)

gusset_se = gusset(1, -1)

gusset_sw = gusset(-1, -1)

assembly = base.union(flange_east).union(flange_west).union(flange_north).union(flange_south)
assembly = assembly.union(gusset_ne).union(gusset_nw).union(gusset_se).union(gusset_sw)

octagon = cq.Workplane("XY").polygon(8, octagon_diameter).extrude(plate_thickness+1)
assembly = assembly.cut(octagon)

cyl = cq.Workplane("XY").circle(hole_diameter/2).extrude(plate_thickness+0.2)
cone = cq.Solid.makeCone(countersink_diameter/2, hole_diameter/2, 2).translate((0,0,plate_thickness-2))
hole_shape = cyl.union(cone)

east_points = [( (plate_width/2)+(flange_length/2), y) for y in (-hole_spacing, 0, hole_spacing)]
west_points = [( -(plate_width/2)-(flange_length/2), y) for y in (-hole_spacing, 0, hole_spacing)]
north_points = [( x, (plate_height/2)+(flange_length/2)) for x in (-hole_spacing, 0, hole_spacing)]
south_points = [( x, -(plate_height/2)-(flange_length/2)) for x in (-hole_spacing, 0, hole_spacing)]
all_points = east_points + west_points + north_points + south_points

holes = cq.Workplane("XY")
for pt in all_points:
    holes = holes.union(hole_shape.translate((pt[0], pt[1], 0)))
assembly = assembly.cut(holes)

result = assembly.edges("|Z").chamfer(chamfer_dim)
