import cadquery as cq
from types import SimpleNamespace as Measures

lever = Measures(
    length=80.0,
    width=20.0,
    thickness=8.0,
    outer_fillet_radius=1.5,
    pivot=Measures(
        x_offset=10.0,
        diameter=10.0
    ),
    slot=Measures(
        length=30.0,
        width=6.0,
        x_center=40.0,
        fillet_radius=0.5
    ),
    mounting=Measures(
        spacing=45.0,
        diameter=4.0,
        cbore_diameter=7.0,
        cbore_depth=3.0,
        y_offset=5.0
    )
)

base = (
    cq.Workplane('XY')
    .box(lever.length, lever.width, lever.thickness)
    .edges('|Z')
    .fillet(lever.outer_fillet_radius)
)

slot_cut = (
    base
    .faces('>Z')
    .workplane()
    .center(lever.slot.x_center - lever.length/2, 0)
    .rect(lever.slot.length, lever.slot.width)
    .cutBlind(lever.thickness)
    .faces('>Z')
    .edges()
    .fillet(lever.slot.fillet_radius)
)

pivot_hole = (
    slot_cut
    .faces('>Z')
    .workplane()
    .center(lever.pivot.x_offset - lever.length/2, 0)
    .hole(lever.pivot.diameter)
)

mounting = (
    pivot_hole
    .faces('<Z')
    .workplane()
    .pushPoints([
        (-lever.mounting.spacing/2, lever.mounting.y_offset),
        (lever.mounting.spacing/2, lever.mounting.y_offset)
    ])
    .cboreHole(
        lever.mounting.diameter,
        lever.mounting.cbore_diameter,
        lever.mounting.cbore_depth
    )
)

result = mounting