import cadquery as cq
from types import SimpleNamespace as Measures

# Parameters
p = Measures(
    total_width = 80.0,
    total_depth = 20.0,
    base_thickness = 10.0,
    step_extra_thickness = 8.0,
    step_width = 30.0,
    arc_outer_radius = 40.0,
    chamfer_size = 5.0,
    hole_spacing = 40.0,
    hole_depth_offset = 5.0,
    bolt_diameter = 4.0,
    head_diameter = 7.0,
    head_height = 3.0,
)
# Derived measures
p.half_width = p.total_width / 2.0
p.arc_center_radius = p.arc_outer_radius

# Base arc block profile and extrusion
base = (
    cq.Workplane("XY")
    .center(-p.half_width, 0)
    .lineTo(p.half_width, 0)
    .radiusArc((-p.half_width, 0), p.arc_center_radius)
    .close()
    .extrude(p.base_thickness)
)
# Step region on top face
step = (
    base.faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(p.step_width, p.total_depth)
    .extrude(p.step_extra_thickness)
)
# Combine base and step
result = base.union(step)
# Chamfer top edges
result = result.edges(">Z").chamfer(p.chamfer_size)
# Counterbore holes pattern
hole_positions = [
    ( p.hole_spacing/2, p.hole_depth_offset),
    (-p.hole_spacing/2, p.hole_depth_offset)
]
for x, y in hole_positions:
    result = (
        result.faces(">Z")
        .workplane()
        .center(x, y)
        .cboreHole(p.bolt_diameter, p.head_diameter, p.head_height)
    )
