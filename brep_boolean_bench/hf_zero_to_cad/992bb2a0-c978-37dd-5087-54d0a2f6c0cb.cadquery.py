import cadquery as cq

outer_width = 80.0
outer_depth = 60.0
outer_height = 30.0
wall_thickness = 2.0
base_thickness = 4.0
pcb_width = 50.0
pcb_depth = 40.0
vent_region_width = 70.0
vent_region_depth = 50.0
vent_slot_spacing = 8.0
vent_slot_width = 2.5
mount_hole_dia = 3.0
mount_hole_offset = 12.0
chamfer_dist = 0.5
rib_width = 3.0
rib_height = 6.0

x_count = int(vent_region_width // vent_slot_spacing)
y_count = int(vent_region_depth // vent_slot_spacing)
slot_points = []
for i in range(x_count):
    x = -vent_region_width/2 + vent_slot_spacing/2 + i*vent_slot_spacing
    for j in range(y_count):
        y = -vent_region_depth/2 + vent_slot_spacing/2 + j*vent_slot_spacing
        slot_points.append((x, y))

result = (
    cq.Workplane("XY")
    .box(outer_width, outer_depth, outer_height, centered=(True, True, False))
    .faces(">Z or <Z")
    .shell(-wall_thickness)
    .faces("<Z")
    .box(outer_width-2*wall_thickness, outer_depth-2*wall_thickness, base_thickness,
         centered=(True, True, False), combine=True)
    .faces(">Z")
    .workplane()
    .rect(pcb_width, pcb_depth)
    .cutBlind(-5.0)
    .workplane()
    .pushPoints(slot_points)
    .rect(vent_slot_width, vent_slot_width)
    .cutThruAll()
    .faces(">X")
    .workplane()
    .pushPoints([(mount_hole_offset, base_thickness+2), (-mount_hole_offset, base_thickness+2)])
    .hole(mount_hole_dia)
    .faces("<X")
    .workplane()
    .pushPoints([(mount_hole_offset, base_thickness+2), (-mount_hole_offset, base_thickness+2)])
    .hole(mount_hole_dia)
    .faces("<Z")
    .workplane()
    .rect(rib_width, pcb_depth)
    .extrude(rib_height)
    .edges("|Z")
    .chamfer(chamfer_dist)
)
