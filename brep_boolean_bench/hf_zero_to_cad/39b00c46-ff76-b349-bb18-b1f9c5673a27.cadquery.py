import cadquery as cq
BS = cq.selectors.BoxSelector
length = 100
thickness = 8
height = 30
edge_chamfer = 0.8
hole_diameter = 5
hole_margin = 10
hole_count = 6
hole_spacing = (length - 2 * hole_margin) / (hole_count - 1)
mount_hole_dia = 4
mount_offset = 8
rib_width = 12
rib_height = 20
rib_thickness = thickness
rib_offset = length / 4
# Base plate
base = cq.Workplane("XY").box(length, thickness, height, centered=(True, True, False))
# Ribs on front and back faces
rib_profile = (
    cq.Workplane("YZ")
    .moveTo(-rib_width / 2, 0)
    .lineTo(rib_width / 2, 0)
    .lineTo(rib_width / 2, rib_height)
    .lineTo(-rib_width / 2, rib_height)
    .close()
    .extrude(rib_thickness)
)
rib_front = rib_profile.translate((rib_offset, thickness / 2, 0))
rib_back = rib_profile.translate((-rib_offset, -thickness / 2, 0))
result = base.union(rib_front).union(rib_back)
# Linear pattern of holes through wall on front face
hole_x_positions = [(-length / 2 + hole_margin + i * hole_spacing) for i in range(hole_count)]
hole_points = [(x, 0) for x in hole_x_positions]
result = (
    result
    .faces(">Y")
    .workplane()
    .pushPoints(hole_points)
    .hole(hole_diameter)
)
# Mounting holes at four corners on bottom face
corner_pts = [
    ( length/2 - mount_offset,  thickness/2 - mount_offset),
    (-length/2 + mount_offset,  thickness/2 - mount_offset),
    (-length/2 + mount_offset, -thickness/2 + mount_offset),
    ( length/2 - mount_offset, -thickness/2 + mount_offset)
]
result = (
    result
    .faces("<Z")
    .workplane()
    .pushPoints(corner_pts)
    .hole(mount_hole_dia)
)
# Chamfer top edges for molding release
result = result.edges(BS((-length/2-1, -thickness/2-1, height-0.01), (length/2+1, thickness/2+1, height+0.01))).chamfer(edge_chamfer)
