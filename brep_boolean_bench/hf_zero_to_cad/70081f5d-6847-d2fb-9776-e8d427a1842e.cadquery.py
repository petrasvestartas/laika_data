import cadquery as cq
BS = cq.selectors.BoxSelector
# Dimensions
plate_length = 80.0
plate_width = 60.0
plate_thickness = 2.0
edge_clearance = 5.0
rib_width = 1.0
rib_height = 5.0
rib_spacing = 4.0
mount_hole_diameter = 4.0
mount_hole_offset = 8.0
inlet_radius = 6.0
inlet_center_offset = 12.0
chamfer_distance = 0.5
# Base plate
base_plate = (
    cq.Workplane("XY")
    .box(plate_length, plate_width, plate_thickness, centered=True)
)
# Rib layout
available_length = plate_length - 2 * edge_clearance
rib_pitch = rib_width + rib_spacing
rib_count = int((available_length + rib_spacing) // rib_pitch)
first_center_x = -plate_length/2 + edge_clearance + rib_width/2
ribs = cq.Workplane("XY")
for i in range(rib_count):
    cx = first_center_x + i * rib_pitch
    rib = (
        cq.Workplane("XY", origin=(cx, 0, plate_thickness/2))
        .rect(rib_width, plate_width - 2 * edge_clearance)
        .extrude(rib_height)
    )
    ribs = ribs.union(rib)
# Combine
part = base_plate.union(ribs)
# Chamfer only base plate vertical edges
edge_selector = BS((-plate_length/2-0.1, -plate_width/2-0.1, 0), (plate_length/2+0.1, plate_width/2+0.1, plate_thickness))
part = part.edges(edge_selector).chamfer(chamfer_distance)
# Mounting holes on bottom face
part = (
    part
    .faces("<Z")
    .workplane()
    .pushPoints([
        (plate_length/2 - mount_hole_offset, plate_width/2 - mount_hole_offset),
        (-plate_length/2 + mount_hole_offset, plate_width/2 - mount_hole_offset),
        (-plate_length/2 + mount_hole_offset, -plate_width/2 + mount_hole_offset),
        (plate_length/2 - mount_hole_offset, -plate_width/2 + mount_hole_offset),
    ])
    .hole(mount_hole_diameter)
)
# Coolant inlet on +X side
part = (
    part
    .faces(">X")
    .workplane(centerOption="CenterOfMass")
    .center(inlet_center_offset, 0)
    .hole(inlet_radius)
)
result = part