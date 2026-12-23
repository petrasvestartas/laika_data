import cadquery as cq
import math

def hypocycloid(t, r1, r2):
    return (
        (r1 - r2) * math.cos(t) + r2 * math.cos(r1 / r2 * t - t),
        (r1 - r2) * math.sin(t) + r2 * math.sin(-(r1 / r2 * t - t))
    )

def epicycloid(t, r1, r2):
    return (
        (r1 + r2) * math.cos(t) - r2 * math.cos(r1 / r2 * t + t),
        (r1 + r2) * math.sin(t) - r2 * math.sin(r1 / r2 * t + t)
    )

def gear_curve(t, r1=6, r2=1):
    if (-1) ** (1 + math.floor(t / (2 * math.pi) * (r1 / r2))) < 0:
        return epicycloid(t, r1, r2)
    else:
        return hypocycloid(t, r1, r2)

# Parameters
gear_height = 12.0
twist_angle = 30.0
bore_diameter = 8.0
plate_length = 80.0
plate_width = 30.0
plate_thickness = 8.0
mount_hole_diameter = 3.0
mount_hole_spacing = 20.0
mount_hole_rows = 2
mount_hole_cols = 3

# Base gear half using cycloidal profile
gear_half = (
    cq.Workplane('XY')
    .parametricCurve(lambda t: gear_curve(t * 2 * math.pi, 6, 1))
    .twistExtrude(gear_height, twist_angle)
)
# Mirror opposite helix
gear_opposite = gear_half.mirror(mirrorPlane='YZ')
# Fuse both helices into a single solid
gear_body = gear_half.union(gear_opposite).combine()
# Central bore
gear_body = (
    gear_body.faces('>Z')
    .workplane()
    .hole(bore_diameter)
)
# Side plate intersecting gear
plate = (
    cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)
# Mounting holes on plate face
plate = (
    plate.faces('>Y')
    .workplane()
    .rarray(mount_hole_spacing, mount_hole_spacing, mount_hole_cols, mount_hole_rows)
    .hole(mount_hole_diameter)
)
# Assemble final part, ensure single solid
result = gear_body.union(plate).combine()
