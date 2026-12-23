import cadquery as cq
from types import SimpleNamespace as Measures

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        # base L shape sketch
        base = (
            cq.Workplane("XY")
            .polyline([
                (0, 0),
                (m.horizontal_length, 0),
                (m.horizontal_length, m.leg_thickness),
                (m.leg_thickness, m.leg_thickness),
                (m.leg_thickness, m.vertical_length),
                (0, m.vertical_length),
                (0, 0)
            ])
            .close()
            .extrude(m.bracket_depth)
        )
        # add rib on top of horizontal leg
        rib = (
            base.faces(">Z")
            .workplane()
            .center(m.horizontal_length/2, m.leg_thickness/2)
            .rect(m.rib_width, m.rib_thickness)
            .extrude(m.rib_height)
        )
        # pocket cutout on vertical leg back face
        pocket = (
            rib.faces("<Y")
            .workplane()
            .center(m.leg_thickness/2, m.vertical_length/2)
            .rect(m.pocket_width, m.pocket_height)
            .cutBlind(-m.bracket_depth)
        )
        # through-hole array on horizontal leg front face
        holes = (
            pocket.faces(">Y")
            .workplane()
            .moveTo(-m.horizontal_length/2 + m.edge_margin, 0)
            .rarray(m.hole_spacing, 0, m.hole_count, 1)
            .hole(m.hole_diameter)
        )
        # chamfer outer edges
        result = (
            holes.edges("|Z and (>X or >Y)")
            .chamfer(m.chamfer_size)
        )
        self.model = result

measures = Measures(
    horizontal_length=80.0,
    vertical_length=60.0,
    leg_thickness=10.0,
    bracket_depth=8.0,
    rib_width=20.0,
    rib_thickness=10.0,
    rib_height=6.0,
    pocket_width=6.0,
    pocket_height=20.0,
    edge_margin=12.0,
    hole_diameter=4.0,
    hole_count=4,
    hole_spacing= (80.0 - 2*12.0) / (4-1),
    chamfer_size=1.5,
)

result = LBracket(cq.Workplane("XY"), measures).model