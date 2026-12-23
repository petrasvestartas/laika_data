import cadquery as cq

base_width = 80.0
top_width = 40.0
wedge_height = 30.0
depth = 50.0
shell_thickness = 2.0
fillet_radius = 1.0
clearance_hole_diameter = 5.0
pocket_width = 20.0
pocket_height = 10.0

half_base = base_width / 2.0
half_top = top_width / 2.0

profile = (
    cq.Workplane("XY")
    .polyline([
        (-half_base, 0),
        (half_base, 0),
        (half_top, wedge_height),
        (-half_top, wedge_height),
        (-half_base, 0)
    ])
    .close()
    .extrude(depth)
)

with_pocket = (
    profile
    .workplane(offset=0)
    .center(0, wedge_height / 4)
    .rect(pocket_width, pocket_height)
    .cutBlind(-depth)
)

hollow = with_pocket.shell(shell_thickness)

filleted = hollow.edges().fillet(fillet_radius)

result = filleted.hole(clearance_hole_diameter)
