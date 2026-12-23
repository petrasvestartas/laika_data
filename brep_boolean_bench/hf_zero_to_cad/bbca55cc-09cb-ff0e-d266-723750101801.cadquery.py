import cadquery as cq
from types import SimpleNamespace as Measures

params = Measures(
    outer_diameter=80.0,
    inner_diameter=30.0,
    height=50.0,
    chamfer=2.0,
    groove_radial_depth=4.0,
    groove_height=5.0,
    groove_position=20.0,
    central_hole_diameter=10.0
)

class ZSpacer:
    def __init__(self, p):
        self.p = p
    def build(self):
        p = self.p
        r_inner = p.inner_diameter/2.0
        r_outer = p.outer_diameter/2.0
        r_groove = r_outer - p.groove_radial_depth
        profile = (
            cq.Workplane('XZ')
            .moveTo(r_inner, 0)
            .lineTo(r_inner, p.height)
            .lineTo(r_outer, p.height)
            .lineTo(r_outer, p.groove_position + p.groove_height)
            .lineTo(r_groove, p.groove_position + p.groove_height)
            .lineTo(r_groove, p.groove_position)
            .lineTo(r_outer, p.groove_position)
            .lineTo(r_outer, 0)
            .close()
        )
        solid = profile.revolve()
        hole = cq.Workplane('XY').circle(p.central_hole_diameter/2).extrude(p.height*1.1)
        solid = solid.cut(hole)
        solid = solid.edges('>Z').chamfer(p.chamfer)
        return solid

result = ZSpacer(params).build()
