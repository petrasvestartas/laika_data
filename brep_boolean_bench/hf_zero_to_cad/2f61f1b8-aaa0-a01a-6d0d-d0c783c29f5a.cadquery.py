import cadquery as cq

leg_length = 80.0
base_thickness = 10.0
extrude_height = 30.0
taper_angle = -5.0
hole_diameter = 6.5
hole_offset = 12.0
cavity_margin = 1.0
cavity_width = base_thickness - 2 * cavity_margin
cavity_length = leg_length - 2 * cavity_margin
chamfer_dist = 1.0

# Define L‑shape cross‑section
pts = [
    (0, 0),
    (leg_length, 0),
    (leg_length, base_thickness),
    (base_thickness, base_thickness),
    (base_thickness, leg_length),
    (0, leg_length),
]

result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_height, taper=taper_angle)
    .edges()
    .chamfer(chamfer_dist)
)

# Internal weight‑reduction cavity (through pocket)
result = (
    result.faces(">Z")
    .workplane()
    .center(base_thickness/2, leg_length/2)
    .rect(cavity_width, cavity_length)
    .cutBlind(-extrude_height + 0.1)
)

# Clearance holes on each leg near the outer ends
result = (
    result.faces(">Z")
    .workplane()
    .center(leg_length - hole_offset, base_thickness/2)
    .circle(hole_diameter/2)
    .cutBlind(-extrude_height)
)

result = (
    result.faces(">Z")
    .workplane()
    .center(base_thickness/2, leg_length - hole_offset)
    .circle(hole_diameter/2)
    .cutBlind(-extrude_height)
)
