import cadquery as cq
from types import SimpleNamespace as Measures

m = Measures(
    plate_width = 80.0,
    plate_depth = 60.0,
    plate_thickness = 5.0,
    rib_height = 3.0,
    rib_width = 2.0,
    boss_width = 30.0,
    boss_depth = 20.0,
    boss_height = 4.0,
    dovetail_width = 15.0,
    dovetail_height = 8.0,
    dovetail_angle = 30.0,
    chamfer_size = 0.5,
    hole_diameter = 4.0,
    hole_offset = 10.0
)

# base plate
base = (
    cq.Workplane("XY")
    .rect(m.plate_width, m.plate_depth)
    .extrude(m.plate_thickness)
)

# central boss on top face
boss = (
    base.faces(">Z").workplane()
    .rect(m.boss_width, m.boss_depth)
    .extrude(m.boss_height)
)

# peripheral rib: extrude rim then cut inner void
rib_outer = (
    boss.faces(">Z").workplane()
    .rect(m.plate_width, m.plate_depth)
    .extrude(m.rib_height)
)

rib_inner_cut = (
    rib_outer.faces(">Z").workplane()
    .rect(m.plate_width - 2*m.rib_width, m.plate_depth - 2*m.rib_width)
    .extrude(m.rib_height)
)

rib = rib_outer.cut(rib_inner_cut)

# dovetail slot on +X side
# calculate half height and half width of slot
import math
half_ht = m.dovetail_height / 2.0
half_wd = m.dovetail_width / 2.0
angle_rad = math.radians(m.dovetail_angle)
# slope offset based on angle
slope = half_ht * math.tan(angle_rad)

slot_profile = (
    cq.Workplane("YZ")
    .center(m.plate_thickness/2 + 0.01, 0)  # offset slightly into material
    .polyline([
        (0, -half_ht),
        (slope, -half_ht),
        (half_wd, 0),
        (slope, half_ht),
        (0, half_ht),
        (-slope, half_ht),
        (-half_wd, 0),
        (-slope, -half_ht),
        (0, -half_ht)
    ])
    .close()
    .extrude(m.plate_width + 2.0)  # ensure full cut through
)

with_slot = rib.cut(slot_profile)

# mounting holes pattern near four corners, on top of rib
holes = (
    with_slot.faces(">Z").workplane()
    .pushPoints([
        (m.plate_width/2 - m.hole_offset, m.plate_depth/2 - m.hole_offset),
        (-m.plate_width/2 + m.hole_offset, m.plate_depth/2 - m.hole_offset),
        (-m.plate_width/2 + m.hole_offset, -m.plate_depth/2 + m.hole_offset),
        (m.plate_width/2 - m.hole_offset, -m.plate_depth/2 + m.hole_offset)
    ])
    .hole(m.hole_diameter)
)

# chamfers on outer edges of rib
result = (
    holes.edges("(>Z and (|X or |Y))")
    .chamfer(m.chamfer_size)
)
