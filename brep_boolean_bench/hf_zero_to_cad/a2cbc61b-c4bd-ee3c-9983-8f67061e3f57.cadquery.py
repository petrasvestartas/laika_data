import cadquery as cq
import math

outer_width = 80.0
outer_height = 60.0
length = 100.0
gusset_width = 15.0
gusset_height = 10.0
fillet_radius = 2.0
shell_thickness = 1.5
hole_diameter = 5.0
hole_spacing_x = 30.0
hole_spacing_y = 20.0
hole_rows = 2
hole_columns = 2

base = cq.Workplane("XY").box(outer_width, outer_height, length)

def triangular_gusset():
    return (
        cq.Workplane("XY")
        .polyline([
            (0, 0),
            (gusset_width, 0),
            (0, gusset_height)
        ])
        .close()
        .extrude(length, True)
    )

offset_x = (outer_width / 2) - gusset_width / 2
offset_y = (outer_height / 2) - gusset_height / 2

gusset_base = triangular_gusset()
# +X,+Y corner
gusset_pp = gusset_base.translate(( offset_x,  offset_y, 0))
# -X,+Y corner
gusset_np = gusset_base.rotate((0, 0, 0), (0, 0, 1), 90).translate((-offset_x,  offset_y, 0))
# +X,-Y corner
gusset_pn = gusset_base.rotate((0, 0, 0), (0, 0, 1), -90).translate(( offset_x, -offset_y, 0))
# -X,-Y corner
gusset_nn = gusset_base.rotate((0, 0, 0), (0, 0, 1), 180).translate((-offset_x, -offset_y, 0))

assembly = base.union(gusset_pp).union(gusset_np).union(gusset_pn).union(gusset_nn)
assembly = assembly.edges("((>X or <X) or (>Y or <Y)) and |Z").fillet(fillet_radius)
assembly = assembly.shell(shell_thickness)

hole_points = []
for i in range(hole_columns):
    for j in range(hole_rows):
        x = -outer_width / 2 + hole_spacing_x * (i + 1)
        y = -outer_height / 2 + hole_spacing_y * (j + 1)
        hole_points.append((x, y))
result = (
    assembly.faces(">Z")
    .workplane()
    .pushPoints(hole_points)
    .hole(hole_diameter)
)
