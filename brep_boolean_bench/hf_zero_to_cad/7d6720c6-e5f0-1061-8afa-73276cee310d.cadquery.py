import cadquery as cq

# Parameters
frame_height = 80.0
outer_radius = 25.0
inner_radius = 15.0
wall_thickness = outer_radius - inner_radius
rib_thickness = 2.0
rib_height = 10.0
rib_z = 30.0
chamfer_size = 1.0
hole_diameter = 6.0
hole_depth = 8.0
hole_z = frame_height / 2.0

# Base outer cylinder
outer_cyl = cq.Workplane('XY').circle(outer_radius).extrude(frame_height)
# Inner cavity removal
inner_cyl = cq.Workplane('XY').circle(inner_radius).extrude(frame_height)
base = outer_cyl.cut(inner_cyl)
# External rib as a larger radius cylinder segment
rib = (
    cq.Workplane('XY')
    .circle(outer_radius + rib_thickness)
    .extrude(rib_height)
    .translate((0, 0, rib_z))
)
combined = base.union(rib)
# Chamfer top edge
chamfered_top = combined.faces('>Z').edges().chamfer(chamfer_size)
# Chamfer bottom edge
chamfered = chamfered_top.faces('<Z').edges().chamfer(chamfer_size)
# Blind tapped hole (radial) on outer side
hole = (
    cq.Workplane('YZ')
    .center(outer_radius, hole_z)
    .circle(hole_diameter / 2.0)
    .extrude(-hole_depth)
)
final = chamfered.cut(hole)
result = final