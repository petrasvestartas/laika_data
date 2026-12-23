import cadquery as cq
from types import SimpleNamespace as Measures

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        base = (
            cq.Workplane("XY")
            .moveTo(0, 0)
            .lineTo(m.horizontal_length, 0)
            .lineTo(m.horizontal_length, m.thickness)
            .lineTo(m.thickness, m.thickness)
            .lineTo(m.thickness, m.vertical_height)
            .lineTo(0, m.vertical_height)
            .close()
            .extrude(m.depth)
            .edges("|Z")
            .fillet(m.fillet_radius)
        )
        base = (
            base
            .faces(">Z")
            .workplane(centerOption="CenterOfBoundBox")
            .move(m.hole_offset_x, m.hole_offset_y)
            .rect(m.hole_pattern_spacing_x, m.hole_pattern_spacing_y, forConstruction=True)
            .vertices()
            .cboreHole(m.hole_clearance, m.hole_cbore_dia, m.hole_cbore_depth)
        )
        if m.gusset:
            base = (
                base
                .faces("<X")
                .workplane(centerOption="CenterOfBoundBox")
                .move(m.thickness/2, m.thickness/2)
                .lineTo(m.gusset_length, 0)
                .lineTo(0, m.gusset_height)
                .close()
                .extrude(-m.gusset_thickness)
            )
        rib_count = int((m.vertical_height - 2 * m.rib_margin) / m.rib_spacing) + 1
        base = (
            base
            .faces("<X")
            .workplane(centerOption="CenterOfBoundBox")
            .move(0, m.rib_margin)
            .rarray(0, m.rib_spacing, 1, rib_count, center=False)
            .rect(m.rib_width, m.rib_thickness)
            .cutBlind(-m.rib_depth)
        )
        self.model = base

measures = Measures(
    horizontal_length=80.0,
    vertical_height=70.0,
    thickness=10.0,
    depth=8.0,
    hole_clearance=4.0,
    hole_cbore_dia=6.0,
    hole_cbore_depth=2.0,
    hole_offset_x=20.0,
    hole_offset_y=10.0,
    hole_pattern_spacing_x=30.0,
    hole_pattern_spacing_y=0.0,
    gusset=True,
    gusset_length=15.0,
    gusset_height=15.0,
    gusset_thickness=2.0,
    rib_width=2.0,
    rib_thickness=4.0,
    rib_depth=5.0,
    rib_spacing=8.0,
    rib_margin=5.0,
    rib_offset=1.0,
    fillet_radius=1.5,
)

result = LBracket(cq.Workplane("XY"), measures).model