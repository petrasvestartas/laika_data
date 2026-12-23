import cadquery as cq

arm_length = 80.0
arm_width = 30.0
arm_thickness = 12.0
pivot_radius = 10.0
snap_beam_length = 20.0
snap_beam_width = 6.0
snap_beam_notch_depth = 2.0
pin_hole_diameter = 5.0
pin_hole_offset = arm_length * 0.25
chamfer_dist = 1.0

base = (
    cq.Workplane("YZ")
    .rect(arm_width, arm_thickness)
    .extrude(arm_length)
)

base = (
    base.faces(">X")
    .workplane()
    .circle(pivot_radius)
    .extrude(pivot_radius)
)

beam_center_x = arm_length * 0.5

base = (
    base.faces(">Y")
    .workplane()
    .center(beam_center_x, 0)
    .rect(snap_beam_length, arm_thickness)
    .extrude(snap_beam_width)
)

base = (
    base.faces(">Y")
    .workplane()
    .center(beam_center_x, 0)
    .rect(snap_beam_width * 0.8, snap_beam_notch_depth)
    .cutBlind(-snap_beam_width * 0.9)
)

base = (
    base.faces(">X")
    .workplane()
    .center(pin_hole_offset, 0)
    .hole(pin_hole_diameter)
)

result = base.edges("|Z").chamfer(chamfer_dist)
