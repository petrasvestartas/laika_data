import cadquery as cq

pipe_outer_radius = 5.0
pipe_wall_thickness = 0.8
pipe_inner_radius = pipe_outer_radius - pipe_wall_thickness
elbow_center_radius = 30.0
fillet_radius = 0.2

path = (
    cq.Workplane('XY')
    .moveTo(elbow_center_radius, 0)
    .radiusArc((0, elbow_center_radius), elbow_center_radius)
    .wire()
)

profile = (
    cq.Workplane('XZ')
    .circle(pipe_outer_radius)
    .circle(pipe_inner_radius)
)

elbow = profile.sweep(path, multisection=False)
selected_edges = elbow.edges().filter(lambda edge: edge.geomType() == 'CIRCLE')
result = selected_edges.fillet(fillet_radius)
