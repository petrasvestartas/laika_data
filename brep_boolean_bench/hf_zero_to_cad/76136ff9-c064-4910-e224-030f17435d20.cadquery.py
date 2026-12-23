import cadquery as cq

arm_length = 80.0
arm_width = 20.0
arm_height = 10.0
wall_thickness = 2.0
flange_length = 30.0
flange_width = 25.0
flange_thickness = 5.0
pilot_hole_diameter = 4.0
pilot_hole_offset = 10.0
chamfer_size = 0.5
rib_height = 2.0
rib_width = 5.0
rib_thickness = 1.5
notch_depth = 8.0

base_profile = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (arm_length, 0),
        (arm_length, arm_width),
        (arm_length - 10, arm_width),
        (arm_length - 10, arm_width - notch_depth),
        (0, arm_width - notch_depth)
    ])
    .close()
)

arm_block = base_profile.extrude(arm_height)

rib = (
    cq.Workplane("XY")
    .center(arm_length / 2, arm_width / 2)
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
    .translate((0, 0, arm_height - rib_height))
)
arm_with_rib = arm_block.union(rib)

arm_shell = arm_with_rib.shell(wall_thickness)

flange = (
    arm_shell.faces(">X")
    .workplane()
    .rect(flange_length, flange_width)
    .extrude(flange_thickness)
)

combined = arm_shell.union(flange)

pilot = (
    combined.faces(">X")
    .workplane()
    .center(pilot_hole_offset, 0)
    .hole(pilot_hole_diameter)
)

result = pilot.edges(">X").chamfer(chamfer_size)
