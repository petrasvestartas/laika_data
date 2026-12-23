import cadquery as cq

triangle_side = 80.0
prism_length = 100.0
wall_thickness = 4.0
fillet_radius = 3.0
hole_diameter = 5.0
hole_spacing = 20.0
hole_rows = 2
hole_cols = 3
tap_depth = 15.0
chamfer_distance = 0.5

base = (cq.Workplane("XY")
        .polygon(3, triangle_side)
        .extrude(prism_length))

hollow = base.shell(-wall_thickness)

filleted = hollow.edges().fillet(fillet_radius)

hole_face = filleted.faces(">X")
holes = (hole_face.workplane(centerOption="CenterOfMass")
        .rarray(hole_spacing, hole_spacing, hole_cols, hole_rows)
        .hole(hole_diameter, tap_depth))

final = holes.edges("%CIRCLE").chamfer(chamfer_distance)

result = final