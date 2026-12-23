import cadquery as cq

bracket_width = 60
bracket_height = 40
bracket_thickness = 10
rib_width = 8
rib_height = 12
rib_spacing = 6
num_ribs = 3
chamfer_distance = 1.5
thread_hole_diameter = 5

base = (
    cq.Workplane("XY")
    .rect(bracket_width, bracket_height)
    .extrude(bracket_thickness)
)

cutout = (
    cq.Workplane("XY")
    .rect(bracket_width - bracket_thickness, bracket_height - bracket_thickness)
    .translate((bracket_thickness/2, bracket_thickness/2, 0))
    .extrude(bracket_thickness)
)

bracket = base.cut(cutout)

ribs = []
for i in range(num_ribs):
    y_center = -bracket_height/2 + bracket_thickness + rib_height/2 + i * (rib_height + rib_spacing)
    rib = (
        cq.Workplane("XY")
        .rect(rib_width, rib_height)
        .extrude(bracket_thickness)
        .translate((-bracket_width/2 + rib_width/2 - 1, y_center, 0))
    )
    ribs.append(rib)

bracket = bracket.union(*ribs)

bracket = bracket.faces(">Z").edges().chamfer(chamfer_distance)

hole_center_x = -bracket_width/2 + bracket_thickness/2
hole_center_y = -bracket_height/2 + bracket_thickness/2

result = (
    bracket
    .faces(">Z")
    .workplane()
    .center(hole_center_x, hole_center_y)
    .hole(thread_hole_diameter)
)
