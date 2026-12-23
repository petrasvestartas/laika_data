import cadquery as cq
from types import SimpleNamespace as Measures

class HeavyWallBracket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        back_solid = (
            cq.Workplane("XZ")
            .rect(m.plate_width, m.plate_height)
            .extrude(m.plate_thickness)
        )
        front_solid = (
            cq.Workplane("XZ")
            .rect(m.front_extension, m.plate_height)
            .translate((m.plate_width/2 + m.front_extension/2, 0))
            .extrude(m.plate_thickness)
        )
        base = back_solid.union(front_solid)
        gusset = (
            cq.Workplane("XZ")
            .polyline([
                (m.plate_width/2, -m.plate_height/2),
                (m.plate_width/2, m.plate_height/2),
                (m.plate_width/2 + m.gusset_thickness, 0),
                (m.plate_width/2, -m.plate_height/2)
            ])
            .close()
            .extrude(m.plate_thickness)
        )
        bracket_raw = base.union(gusset)
        bracket_chamfered = bracket_raw.edges("|X or |Y or |Z").chamfer(m.chamfer)
        pocket = (
            bracket_chamfered.faces(">X").workplane()
            .center(0, 0)
            .rect(m.pocket_width, m.pocket_height)
            .cutBlind(m.pocket_depth)
        )
        start = -((m.hole_rows - 1) * m.hole_spacing) / 2
        hole_positions = []
        for i in range(m.hole_rows):
            for j in range(m.hole_cols):
                x = start + i * m.hole_spacing
                y = start + j * m.hole_spacing
                hole_positions.append((x, y))
        drilled = (
            pocket.faces("<X").workplane()
            .pushPoints(hole_positions)
            .hole(m.hole_diameter)
        )
        self.model = drilled

m = Measures(
    plate_width=80.0,
    plate_height=30.0,
    plate_thickness=8.0,
    front_extension=40.0,
    gusset_thickness=6.0,
    pocket_width=30.0,
    pocket_height=20.0,
    pocket_depth=8.0,
    hole_diameter=5.0,
    hole_rows=2,
    hole_cols=2,
    hole_spacing=20.0,
    chamfer=0.4
)

bracket = HeavyWallBracket(cq.Workplane("XY"), m)
result = bracket.model