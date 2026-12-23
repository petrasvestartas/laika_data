import cadquery as cq

arm_length = 30
arm_width = 10
arm_thickness = 5
hub_radius = 12
hub_height = arm_thickness
clearance_hole_diameter = 4
hole_offset_from_hub = 6
hole_offset_from_end = 5
fillet_radius = 1
chamfer_distance = 0.8

cross_section = (
    cq.Workplane("XY")
    .sketch()
    .rect(arm_width, arm_length * 2)
    .rect(arm_length * 2, arm_width)
    .finalize()
)
cross_body = cross_section.extrude(arm_thickness)

hub_body = (
    cq.Workplane("XY")
    .circle(hub_radius)
    .extrude(hub_height)
)

result = cross_body.union(hub_body)

result = result.edges("|Z").chamfer(chamfer_distance)

pos1 = hub_radius + hole_offset_from_hub
pos2 = arm_length - hole_offset_from_end
hole_positions = []
for sign in (1, -1):
    hole_positions.append((sign * pos1, 0))
    hole_positions.append((sign * pos2, 0))
    hole_positions.append((0, sign * pos1))
    hole_positions.append((0, sign * pos2))

result = result.faces(">Z").workplane().pushPoints(hole_positions).hole(clearance_hole_diameter)

result = result.edges().fillet(fillet_radius)
