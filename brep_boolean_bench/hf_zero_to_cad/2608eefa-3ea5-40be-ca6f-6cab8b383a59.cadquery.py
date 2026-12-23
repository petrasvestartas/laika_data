import cadquery as cq
from types import SimpleNamespace as Measures

horizontal_length = 80.0
vertical_height = 70.0
arm_thickness = 12.0
bracket_thickness = 8.0
fillet_radius = 2.0
boss_radius = 6.0
boss_height = 5.0
slot_width = 4.0
slot_length = 30.0
hole_diameter = 6.0
hole_spacing = 30.0

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        vertical = (
            cq.Workplane("XY")
            .box(m.arm_thickness, m.vertical_height, m.bracket_thickness)
            .translate((m.arm_thickness/2, m.vertical_height/2, 0))
        )
        horizontal = (
            cq.Workplane("XY")
            .box(m.horizontal_length, m.arm_thickness, m.bracket_thickness)
            .translate((m.horizontal_length/2, m.arm_thickness/2, 0))
        )
        base = vertical.union(horizontal)
        base = base.fillet(m.fillet_radius)
        boss = (
            cq.Workplane("XY")
            .circle(m.boss_radius)
            .extrude(m.boss_height)
            .translate((m.arm_thickness/2, m.arm_thickness/2, m.bracket_thickness/2 - m.boss_height/2))
        )
        base = base.union(boss)
        slot = (
            cq.Workplane("XY")
            .rect(m.slot_length, m.slot_width)
            .extrude(m.bracket_thickness)
            .translate((m.horizontal_length/2, m.arm_thickness/2, 0))
        )
        base = base.cut(slot)
        base = (
            base.faces(">X")
            .workplane()
            .pushPoints([(-m.hole_spacing/2, 0), (m.hole_spacing/2, 0)])
            .hole(m.hole_diameter)
        )
        self.model = base

measures = Measures(
    horizontal_length=horizontal_length,
    vertical_height=vertical_height,
    arm_thickness=arm_thickness,
    bracket_thickness=bracket_thickness,
    fillet_radius=fillet_radius,
    boss_radius=boss_radius,
    boss_height=boss_height,
    slot_width=slot_width,
    slot_length=slot_length,
    hole_diameter=hole_diameter,
    hole_spacing=hole_spacing,
)

result = LBracket(cq.Workplane("XY"), measures).model