import cadquery as cq
import math
plate_length = 100.0
plate_width = 60.0
plate_thickness = 10.0
slope_length = 50.0
slope_angle = 30.0
slope_dx = slope_length * math.cos(math.radians(slope_angle))
slope_dy = slope_length * math.sin(math.radians(slope_angle))
arc_control_y = plate_width / 2.0
fillet_radius = 2.0
hole_diameter = 5.0
hole_spacing = 30.0
rib_width = 10.0
rib_height = 5.0
chamfer_distance = 1.0
result = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(plate_length, 0)
    .lineTo(plate_length, plate_width)
    .lineTo(plate_length - slope_dx, plate_width + slope_dy)
    .threePointArc((0, arc_control_y), (0, 0))
    .close()
    .extrude(plate_thickness)
    .edges().filter(lambda e: e.startPoint().x > plate_length - slope_dx/2).fillet(fillet_radius)
    .faces(">Z").workplane()
    .pushPoints([
        (hole_spacing/2, hole_spacing/2),
        (plate_length - hole_spacing/2, hole_spacing/2),
        (hole_spacing/2, plate_width - hole_spacing/2),
        (plate_length - hole_spacing/2, plate_width - hole_spacing/2)
    ])
    .hole(hole_diameter)
    .faces("<Z").workplane()
    .rect(rib_width, rib_height)
    .cutBlind(-rib_height)
    .edges("|Z").chamfer(chamfer_distance)
)
