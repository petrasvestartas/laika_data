import cadquery as cq
from types import SimpleNamespace as Measures

meas = Measures(
    plate_width=80.0,
    plate_depth=80.0,
    plate_thickness=5.0,
    rib_height=4.0,
    rib_thickness=5.0,
    fillet_radius=2.0,
    hole_diameter=6.0,
    hole_offset=20.0,
)

base = cq.Workplane("XY").box(meas.plate_width, meas.plate_depth, meas.plate_thickness)

rib_outer = (
    cq.Workplane("XY")
    .box(meas.plate_width, meas.plate_depth, meas.rib_height)
    .translate((0, 0, 0.5 * meas.plate_thickness + 0.5 * meas.rib_height))
)

rib_inner_cut = (
    cq.Workplane("XY")
    .box(
        meas.plate_width - 2 * meas.rib_thickness,
        meas.plate_depth - 2 * meas.rib_thickness,
        meas.rib_height + 0.01,
    )
    .translate((0, 0, 0.5 * meas.plate_thickness + 0.5 * meas.rib_height))
)

rib = rib_outer.cut(rib_inner_cut)

combined = base.union(rib)

# Fillet on outer top perimeter edges of the rib
combined = combined.faces(">Z").edges("(>X or >Y or <X or <Y)").fillet(meas.fillet_radius)

result = (
    combined.faces(">Z").workplane()
    .pushPoints([
        (meas.hole_offset, meas.hole_offset),
        (-meas.hole_offset, meas.hole_offset),
        (-meas.hole_offset, -meas.hole_offset),
        (meas.hole_offset, -meas.hole_offset),
    ])
    .hole(meas.hole_diameter)
)
