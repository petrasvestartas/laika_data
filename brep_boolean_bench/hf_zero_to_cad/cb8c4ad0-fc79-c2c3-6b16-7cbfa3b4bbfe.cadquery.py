import cadquery as cq
from types import SimpleNamespace as Measures

short_arm_length = 50.0
long_arm_length = 80.0
leg_thickness = 10.0
bracket_thickness = 8.0
hole_diameter = 5.0
hole_spacing = 12.0
hole_offset_from_inner = 15.0
fillet_radius = 2.0
gusset_length = 30.0
gusset_thickness = 4.0

class ReinforcedLBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        base = (
            cq.Workplane("XY")
            .moveTo(0, 0)
            .lineTo(m.leg_thickness, 0)
            .lineTo(m.leg_thickness, m.short_arm_length)
            .lineTo(0, m.short_arm_length)
            .lineTo(0, m.leg_thickness)
            .lineTo(-(m.long_arm_length - m.leg_thickness), m.leg_thickness)
            .lineTo(-(m.long_arm_length - m.leg_thickness), 0)
            .close()
            .extrude(m.bracket_thickness)
            .edges()
            .fillet(m.fillet_radius)
        )
        gusset = (
            cq.Workplane("XY")
            .workplane(offset=m.bracket_thickness)
            .moveTo(0, 0)
            .rect(m.gusset_length, m.gusset_thickness)
            .extrude(-m.gusset_thickness)
        )
        body = base.union(gusset)
        hole_positions = []
        for i in range(3):
            y = m.hole_offset_from_inner + i * m.hole_spacing
            hole_positions.append((m.leg_thickness / 2, y))
        result = (
            body.faces(">Z").workplane(centerOption="CenterOfBoundBox")
            .pushPoints(hole_positions)
            .hole(m.hole_diameter)
        )
        self.model = result

measures = Measures(
    short_arm_length=short_arm_length,
    long_arm_length=long_arm_length,
    leg_thickness=leg_thickness,
    bracket_thickness=bracket_thickness,
    hole_diameter=hole_diameter,
    hole_spacing=hole_spacing,
    hole_offset_from_inner=hole_offset_from_inner,
    fillet_radius=fillet_radius,
    gusset_length=gusset_length,
    gusset_thickness=gusset_thickness,
)

result = ReinforcedLBracket(cq.Workplane("XY"), measures).model