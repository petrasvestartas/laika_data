import cadquery as cq
from types import SimpleNamespace as Measures

class WallMountBracket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
        self.model = self.base

    def build(self):
        m = self.measures
        profile = (
            cq.Workplane('XY')
            .moveTo(-m.back.width/2, -m.back.thickness/2)
            .lineTo(m.back.width/2, -m.back.thickness/2)
            .lineTo(m.back.width/2, m.back.thickness/2)
            .lineTo(m.foot.step1_width/2, m.back.thickness/2)
            .lineTo(m.foot.step1_width/2, m.back.thickness/2 + m.foot.step1_height)
            .lineTo(m.foot.step2_width/2, m.back.thickness/2 + m.foot.step1_height)
            .lineTo(m.foot.step2_width/2, m.back.thickness/2 + m.foot.step1_height + m.foot.step2_height)
            .lineTo(-m.foot.step2_width/2, m.back.thickness/2 + m.foot.step1_height + m.foot.step2_height)
            .lineTo(-m.foot.step2_width/2, m.back.thickness/2 + m.foot.step1_height)
            .lineTo(-m.foot.step1_width/2, m.back.thickness/2 + m.foot.step1_height)
            .lineTo(-m.foot.step1_width/2, m.back.thickness/2)
            .lineTo(-m.back.width/2, m.back.thickness/2)
            .close()
        )
        solid = profile.extrude(m.extrude_height)
        solid = solid.faces('>Z').workplane().hole(m.clearance_hole_diameter)
        filleted = solid.edges('|Z').fillet(m.fillet_radius)
        self.base = filleted

# Parameter definitions
back_width = 80.0
back_thickness = 8.0
extrude_height = 12.0
step1_width = 40.0
step1_height = 6.0
step2_width = 20.0
step2_height = 6.0
clearance_hole_diameter = 6.0
fillet_radius = 0.5

measures = Measures(
    back=Measures(width=back_width, thickness=back_thickness),
    foot=Measures(step1_width=step1_width, step1_height=step1_height,
                 step2_width=step2_width, step2_height=step2_height),
    extrude_height=extrude_height,
    clearance_hole_diameter=clearance_hole_diameter,
    fillet_radius=fillet_radius
)

result = WallMountBracket(cq.Workplane('XY'), measures).model