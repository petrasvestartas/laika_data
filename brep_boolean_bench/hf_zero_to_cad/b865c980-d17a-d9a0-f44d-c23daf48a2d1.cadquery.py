import cadquery as cq
from types import SimpleNamespace as Measures

class XMountSocket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        outer = (
            cq.Workplane("XY")
            .rect(m.outer_width, m.outer_depth)
            .extrude(m.outer_height)
        )
        interior = (
            cq.Workplane("XY")
            .center(0, 0)
            .rect(m.interior_width, m.interior_depth)
            .extrude(m.outer_height)
        )
        body = outer.cut(interior)
        body = body.edges("|Z").chamfer(m.chamfer)
        body = body.edges("|Z and (not >X) and (not <X)").fillet(m.fillet)
        tab = (
            body
            .faces(">X")
            .workplane()
            .rect(m.tab_width, m.tab_height)
            .extrude(m.tab_thickness)
        )
        hole_positions = [
            (-m.tab_width/2 + i*m.tab_hole_spacing, 0)
            for i in range(1, int(m.tab_width // m.tab_hole_spacing))
        ]
        tab = tab.pushPoints(hole_positions).hole(m.tab_hole_dia)
        result_body = body.union(tab)
        self.model = result_body

measures = Measures(
    outer_width=80.0,
    outer_depth=60.0,
    outer_height=20.0,
    wall_thickness=5.0,
    chamfer=2.0,
    fillet=3.0,
    tab_width=15.0,
    tab_height=20.0,
    tab_thickness=8.0,
    tab_hole_dia=4.0,
    tab_hole_spacing=12.0
)
measures.interior_width = measures.outer_width - 2 * measures.wall_thickness
measures.interior_depth = measures.outer_depth - 2 * measures.wall_thickness

result = XMountSocket(cq.Workplane("XY"), measures).model
