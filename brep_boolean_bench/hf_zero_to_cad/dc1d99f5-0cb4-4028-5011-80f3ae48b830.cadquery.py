import cadquery as cq
from types import SimpleNamespace as Measures

params = Measures(
    plate_diameter=80.0,
    plate_thickness=5.0,
    outer_chamfer=1.0,
    hole_diameter=6.0,
    cbore_diameter=10.0,
    cbore_depth=4.0,
    rib_width=8.0,
    rib_thickness=3.0,
    rib_height=10.0,
    rib_count=8,
    rib_offset_angle=0.0
)

base = (
    cq.Workplane("XY")
    .circle(params.plate_diameter / 2)
    .extrude(params.plate_thickness)
    .edges("<Z")
    .chamfer(params.outer_chamfer)
)

with_counterbore = base.faces(">Z").workplane().cboreHole(
    params.hole_diameter, params.cbore_diameter, params.cbore_depth
)

result = (
    with_counterbore
    .faces(">Z").workplane()
    .polarArray(
        radius=params.plate_diameter / 2 - params.rib_thickness / 2,
        startAngle=params.rib_offset_angle,
        count=params.rib_count,
        angle=360
    )
    .rect(params.rib_width, params.rib_thickness)
    .extrude(params.rib_height)
)
