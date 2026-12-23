import cadquery as cq

channel_width = 80
channel_height = 40
wall_thickness = 5
length = 100
corner_radius = 8
stiffener_thickness = 4
stiffener_height = 30
countersink_diameter = 6
countersink_head_dia = 10
countersink_angle = 82
hole_spacing = 20
hole_count = 3
hole_offset_from_end = 15

inner_width = channel_width - 2 * wall_thickness
inner_height = channel_height - 2 * wall_thickness
inner_corner = max(corner_radius - wall_thickness, 0)

outer = (
    cq.Workplane("XY")
    .box(channel_width, channel_height, length, centered=True)
    .edges("|Z")
    .fillet(corner_radius)
)

inner = (
    cq.Workplane("XY")
    .box(inner_width, inner_height, length + 2, centered=True)
    .edges("|Z")
    .fillet(inner_corner)
)

result = outer.cut(inner)

stiffener = (
    cq.Workplane("XY")
    .rect(stiffener_thickness, stiffener_height)
    .translate((0, -inner_height/2 + stiffener_height/2, 0))
    .extrude(length)
)

result = result.union(stiffener)

face = result.faces(">X")
wp = face.workplane()
points = []
for i in range(hole_count):
    z = -length/2 + hole_offset_from_end + i * hole_spacing
    points.append((z, 0))

result = (
    wp.pushPoints(points)
    .cskHole(countersink_diameter, countersink_head_dia, countersink_angle, depth=wall_thickness + 1)
)
