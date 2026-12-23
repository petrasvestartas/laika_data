import cadquery as cq

panel_width = 80.0
panel_height = 60.0
panel_thickness = 3.0
rib_width = 10.0
rib_thickness = 1.0
chamfer_dist = 1.0
stagger_hole_dia = 2.5
linear_hole_dia = 4.0

base_plate = cq.Workplane('XY').box(panel_width, panel_height, panel_thickness)
base_plate = base_plate.edges().chamfer(chamfer_dist)

rib = cq.Workplane('XY').box(panel_width, rib_width, rib_thickness).translate((0, 0, panel_thickness/2 + rib_thickness/2))

result = base_plate.union(rib)

staggered_points = [
    (-30, -10),
    (0, -10),
    (30, -10),
    (-20, 10),
    (10, 10),
    (40, 10)
]

linear_points = [
    (-40, -25),
    (-20, -25),
    (0, -25),
    (20, -25)
]

result = (
    result
    .faces('>Z')
    .workplane()
    .pushPoints(staggered_points)
    .hole(stagger_hole_dia)
    .pushPoints(linear_points)
    .hole(linear_hole_dia)
)

# final variable
result = result