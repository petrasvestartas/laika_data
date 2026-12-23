import cadquery as cq
from types import SimpleNamespace as Measures

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        # Base L profile using polyline sketch
        base = (
            cq.Workplane("XY")
            .polyline([
                (0, 0),
                (m.long_leg, 0),
                (m.long_leg, m.thickness),
                (m.thickness, m.thickness),
                (m.thickness, m.short_leg),
                (0, m.short_leg),
                (0, 0),
            ])
            .close()
            .extrude(m.thickness)
        )
        # Pocket relief on short arm
        pocket = (
            base.faces(">Z")
            .workplane()
            .move(m.thickness/2, m.thickness + (m.short_leg - m.thickness)/2)
            .rect(m.pocket_width, m.pocket_depth)
            .cutBlind(-m.pocket_depth)
        )
        # Countersink hole on long arm
        with_countersink = (
            pocket.faces(">Z")
            .workplane()
            .move(m.long_leg/2, m.thickness/2)
            .cboreHole(m.hole_diameter, m.countersink_diameter, m.countersink_depth)
        )
        # Mounting holes pattern on short arm
        holes = (
            with_countersink.faces(">Z")
            .workplane()
            .move(m.thickness/2, m.thickness + m.mount_hole_offset)
            .rarray(m.mount_hole_spacing, 0, 2, 1)
            .hole(m.mount_hole_diameter)
        )
        # Apply chamfer to outer vertical edges
        result = (
            holes.edges("|Z")
            .chamfer(m.chamfer)
        )
        self.model = result

m = Measures(
    long_leg=80.0,
    short_leg=50.0,
    thickness=10.0,
    pocket_width=20.0,
    pocket_depth=5.0,
    hole_diameter=4.0,
    countersink_diameter=8.0,
    countersink_depth=3.0,
    mount_hole_diameter=3.0,
    mount_hole_spacing=30.0,
    mount_hole_offset=15.0,
    chamfer=0.5,
)

result = LBracket(cq.Workplane("XY"), m).model