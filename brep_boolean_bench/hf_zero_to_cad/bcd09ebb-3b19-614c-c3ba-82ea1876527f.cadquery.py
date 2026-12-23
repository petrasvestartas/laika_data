import cadquery as cq
from types import SimpleNamespace as Measures

width_long_arm = 80.0
length_short_arm = 50.0
bracket_thickness = 5.0
bracket_height = 12.0
slot_width = 8.0
slot_length_long = 30.0
slot_length_short = 25.0
rib_width = 3.0
rib_height = 4.0
rib_spacing = 6.0
chamfer_distance = 0.5

measures = Measures(
    width_long_arm=width_long_arm,
    length_short_arm=length_short_arm,
    bracket_thickness=bracket_thickness,
    bracket_height=bracket_height,
    slot_width=slot_width,
    slot_length_long=slot_length_long,
    slot_length_short=slot_length_short,
    rib_width=rib_width,
    rib_height=rib_height,
    rib_spacing=rib_spacing,
    chamfer_distance=chamfer_distance,
)

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        pts = [
            (0, 0),
            (m.width_long_arm, 0),
            (m.width_long_arm, m.bracket_thickness),
            (m.bracket_thickness, m.bracket_thickness),
            (m.bracket_thickness, m.length_short_arm),
            (0, m.length_short_arm),
        ]
        base = (
            cq.Workplane("XY")
            .polyline(pts)
            .close()
            .extrude(m.bracket_height)
        )
        base = (
            base.faces(">Z")
            .workplane()
            .center(m.width_long_arm/2 - m.width_long_arm/2, m.bracket_thickness/2 - m.bracket_thickness/2)
            .rect(m.slot_width, m.slot_length_long)
            .cutBlind(-m.bracket_height)
        )
        base = (
            base.faces(">Z")
            .workplane()
            .center(m.bracket_thickness/2 - m.bracket_thickness/2, m.length_short_arm/2 - m.length_short_arm/2)
            .rect(m.slot_width, m.slot_length_short)
            .cutBlind(-m.bracket_height)
        )
        base = base.edges("|Z").chamfer(m.chamfer_distance)
        rib_count_x = int((m.length_short_arm - 2 * m.rib_spacing) / (m.rib_width + m.rib_spacing))
        base = (
            base.faces("<X")
            .workplane()
            .center(m.rib_spacing, m.rib_spacing)
            .rarray(m.rib_spacing + m.rib_width, 0, rib_count_x, 1)
            .rect(m.rib_width, m.rib_height)
            .cutBlind(-m.rib_height)
        )
        rib_count_y = int((m.width_long_arm - 2 * m.rib_spacing) / (m.rib_width + m.rib_spacing))
        base = (
            base.faces("<Y")
            .workplane()
            .center(m.rib_spacing, m.rib_spacing)
            .rarray(0, m.rib_spacing + m.rib_height, 1, rib_count_y)
            .rect(m.rib_width, m.rib_height)
            .cutBlind(-m.rib_height)
        )
        self.model = base

result = LBracket(cq.Workplane("XY"), measures).model
