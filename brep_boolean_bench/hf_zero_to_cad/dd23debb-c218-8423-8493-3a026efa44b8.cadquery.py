import cadquery as cq

arm_length = 100.0
arm_width = 30.0
arm_thickness = 10.0
slot_width = 12.0
slot_length = 8.0
num_slots = 5
slot_spacing = 15.0
fillet_radius = 2.0
chamfer_distance = 0.8

# compute slot positions along Z (length direction)
start_z = (arm_length - (num_slots - 1) * slot_spacing) / 2.0
slot_positions = [(0.0, start_z + i * slot_spacing) for i in range(num_slots)]

result = (
    cq.Workplane("XY")
    .rect(arm_width, arm_thickness)
    .extrude(arm_length)
    .faces(">Y")
    .workplane()
    .pushPoints(slot_positions)
    .rect(slot_width, slot_length)
    .cutBlind(-arm_thickness)
    .edges("|Z")
    .fillet(fillet_radius)
    .edges(">Y")
    .chamfer(chamfer_distance)
)
