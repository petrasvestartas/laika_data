import cadquery as cq
R_out = 45.0
R_inner = 20.0
R_shoulder = 30.0
thickness = 10.0
shoulder_height = 5.0
countersink_diameter = 8.0
countersink_angle = 82.0
fillet_radius = 2.0
edge_clearance = fillet_radius + 1.0
hole_center_radius = R_out - edge_clearance - countersink_diameter/2.0
total_thickness = thickness + shoulder_height
base = (cq.Workplane('XZ')
    .lineTo(R_out, 0)
    .lineTo(R_out, thickness)
    .lineTo(R_shoulder, thickness)
    .lineTo(R_shoulder, thickness + shoulder_height)
    .lineTo(R_inner, thickness + shoulder_height)
    .lineTo(R_inner, 0)
    .close()
)
solid = base.revolve()
solid = (solid
    .faces('>Z')
    .workplane()
    .polarArray(radius=hole_center_radius, count=8, startAngle=0, angle=360)
    .cskHole(countersink_diameter, total_thickness, countersink_angle)
)
result = solid.faces('>Z').edges().fillet(fillet_radius)
