import cadquery as cq

lever_length = 80.0
lever_width = 30.0
lever_thickness = 8.0
taper_len = 20.0
taper_width = lever_width * 0.6
rib_width = 10.0
rib_height = 4.0
hinge_hole_dia = 6.0
hinge_relief_width = 14.0
hinge_relief_depth = 10.0
mount_hole_dia = 4.0
mount_hole_spacing = 20.0

profile_pts = [
    (0, 0),
    (lever_length, 0),
    (lever_length, lever_width),
    (lever_length - taper_len, lever_width),
    (lever_length - taper_len, taper_width),
    (0, taper_width)
]

base = (
    cq.Workplane('XY')
    .polyline(profile_pts)
    .close()
    .extrude(lever_thickness)
)

rib = (
    base
    .faces('>Z')
    .workplane()
    .center(lever_length/2, lever_width/2)
    .rect(rib_width, rib_height)
    .extrude(rib_height)
)

hole_side = (
    rib
    .faces('>Y')
    .workplane()
    .center(lever_length/2, lever_thickness/2)
    .hole(hinge_hole_dia)
)

relief = (
    hole_side
    .faces('>Y')
    .workplane()
    .center(lever_length/2, lever_thickness/2)
    .rect(hinge_relief_width, hinge_relief_depth)
    .cutBlind(-hinge_relief_depth)
)

mounts = (
    relief
    .faces('<Y')
    .workplane()
    .pushPoints([
        (lever_length/2 - mount_hole_spacing/2, lever_thickness/2),
        (lever_length/2 + mount_hole_spacing/2, lever_thickness/2)
    ])
    .hole(mount_hole_dia)
)

result = mounts
