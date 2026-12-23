import cadquery as cq
from types import SimpleNamespace as Measures

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        # Base L‑shape profile using explicit line commands
        base = (
            cq.Workplane("XY")
            .moveTo(0, 0)
            .lineTo(m.horiz_length, 0)
            .lineTo(m.horiz_length, m.leg_width)
            .lineTo(m.leg_width, m.leg_width)
            .lineTo(m.leg_width, m.vert_length)
            .lineTo(0, m.vert_length)
            .close()
            .extrude(m.depth)
        )
        # Stiffening rib anchored at inner corner
        rib = (
            cq.Workplane("XY")
            .rect(m.rib_width, m.rib_length, centered=False)
            .extrude(m.depth)
        )
        solid = base.union(rib)
        # Create six equally spaced holes on the horizontal leg
        hole_spacing = (m.horiz_length - 2 * m.hole_margin) / (m.num_holes - 1)
        points = [
            (m.hole_margin + i * hole_spacing, m.leg_width / 2)
            for i in range(m.num_holes)
        ]
        solid = (
            solid.faces(">Z").workplane()
            .pushPoints(points)
            .hole(m.hole_diameter)
        )
        # Fillet outer vertical edge of the horizontal leg
        solid = solid.edges("(>X and |Y)").fillet(m.fillet_radius)
        self.model = solid

# Parameter definitions
measures = Measures(
    horiz_length=80.0,
    vert_length=60.0,
    leg_width=8.0,
    depth=10.0,
    rib_width=4.0,
    rib_length=30.0,
    num_holes=6,
    hole_diameter=5.0,
    hole_margin=12.0,
    fillet_radius=2.0,
)

result = LBracket(cq.Workplane("XY"), measures).model
