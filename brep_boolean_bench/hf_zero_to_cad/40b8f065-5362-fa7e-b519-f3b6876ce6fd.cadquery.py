import cadquery as cq

base_width = 70
base_thickness = 10
base_height = 5
mount_hole_dia = 5
mount_hole_edge = 10
arm_length = 80
arm_width = 20
arm_thickness = 8
shaft_diameter_root = 12
shaft_diameter_tip = 8
taper_start = 45
shaft_length = 70
key_slot_width = 6
key_slot_depth = 2
key_slot_position = 30
key_slot_length = 15
chamfer_size = 1

base = (
    cq.Workplane("XY")
    .rect(base_width, base_thickness)
    .extrude(base_height)
)

hole_positions = [
    (-base_width/2 + mount_hole_edge, -base_thickness/2 + mount_hole_edge),
    ( base_width/2 - mount_hole_edge, -base_thickness/2 + mount_hole_edge),
    (-base_width/2 + mount_hole_edge,  base_thickness/2 - mount_hole_edge),
    ( base_width/2 - mount_hole_edge,  base_thickness/2 - mount_hole_edge)
]

base = base.faces(">Z").workplane().pushPoints(hole_positions).hole(mount_hole_dia)

arm = base.faces(">X").workplane().rect(arm_width, arm_thickness).extrude(arm_length)

cyl = arm.faces(">X").workplane().circle(shaft_diameter_root/2).extrude(taper_start)

cone_solid = cq.Solid.makeCone(shaft_diameter_root/2, shaft_diameter_tip/2, shaft_length - taper_start)
cone = (
    cq.Workplane()
    .transformed(rotate=(0, 90, 0))
    .add(cone_solid)
    .translate((base_width/2 + arm_length + taper_start, 0, base_height/2))
)

shaft = cyl.union(cone)

assembly = base.union(arm).union(shaft)

X_center = base_width/2 + arm_length + key_slot_position
slot = (
    cq.Workplane("YZ")
    .transformed(offset=(X_center, 0, base_height/2))
    .rect(key_slot_width, key_slot_depth)
    .extrude(key_slot_length)
)

result = assembly.cut(slot)
