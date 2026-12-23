import cadquery as cq

# Parameters
outer_diameter = 80.0
inner_diameter = 60.0
wall_thickness = (outer_diameter - inner_diameter) / 2.0
cap_thickness = 12.0
lip_height = 3.0
chamfer_distance = 1.0
vent_slot_width = 8.0
vent_slot_length = 30.0
rib_width = 4.0
rib_height = 5.0
rib_spacing = 20.0
mount_hole_dia = 6.0
mount_hole_offset = 20.0

R_body = outer_diameter / 2.0
R_inner = inner_diameter / 2.0

# Main body cylinder
body = cq.Workplane('XY').circle(R_body).extrude(cap_thickness)

# Outer lip cylinder on top of body
lip = cq.Workplane('XY').circle(R_body + lip_height).extrude(lip_height).translate((0, 0, cap_thickness))

# Combine body and lip
combined = body.union(lip)

# Hollow out interior cavity
inner_cyl = cq.Workplane('XY').circle(R_inner).extrude(cap_thickness + lip_height)
combined = combined.cut(inner_cyl)

# Vent slot cut on side (through outer wall)
slot = (
    cq.Workplane('YZ')
    .center(R_body + lip_height / 2.0, cap_thickness / 2.0)
    .rect(vent_slot_width, vent_slot_length)
    .extrude(R_body + lip_height)
)
combined = combined.cut(slot)

# External ribs around outer perimeter on lip region
rib_angle = (rib_spacing / (2 * 3.141592653589793 * R_body)) * 360.0
rib_count = max(int(360.0 / rib_angle), 1)

ribs = (
    cq.Workplane('XY')
    .polarArray(R_body, 0, 360, rib_count)
    .rect(rib_width, rib_height)
    .extrude(lip_height)
)
combined = combined.union(ribs)

# Mounting boss with centered hole on top face
combined = (
    combined
    .faces('>Z')
    .workplane()
    .center(mount_hole_offset, 0)
    .hole(mount_hole_dia)
)

# Chamfer outer lip edge
combined = combined.faces('>Z').edges().chamfer(chamfer_distance)

result = combined