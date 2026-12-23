import cadquery as cq
from types import SimpleNamespace as Measures

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        # Create L-shaped profile and extrude to thickness
        self.model = (
            cq.Workplane("XY")
            .moveTo(0, 0)
            .lineTo(0, m.vertical_arm_length)
            .lineTo(m.leg_width, m.vertical_arm_length)
            .lineTo(m.leg_width, m.leg_width)
            .lineTo(m.leg_width + m.horizontal_arm_length, m.leg_width)
            .lineTo(m.leg_width + m.horizontal_arm_length, 0)
            .close()
            .extrude(m.arm_thickness)
            .edges().fillet(m.fillet_radius)
        )
        # Reinforcement rib on bottom of horizontal arm
        self.model = (
            self.model
            .faces("<Z")
            .workplane()
            .center(m.horizontal_arm_length/2, m.leg_width/2)
            .rect(m.leg_width, m.horizontal_arm_length)
            .extrude(-m.rib_thickness)
        )
        # Single through hole in vertical arm (top face)
        self.model = (
            self.model
            .faces(">Z")
            .workplane()
            .center(-m.vertical_arm_length/4, m.leg_width/2)
            .hole(m.hole_diameter)
        )
        # Small chamfer on outer edges for safety
        self.model = self.model.edges("|Z").chamfer(m.chamfer_size)

# Define measures respecting max dimension 100 units
measures = Measures(
    vertical_arm_length=80.0,  # height of vertical leg
    horizontal_arm_length=60.0,  # length of horizontal leg
    leg_width=20.0,  # width of both legs
    arm_thickness=10.0,  # extrusion thickness
    fillet_radius=6.0,  # internal fillet
    rib_thickness=3.0,  # reinforcement rib thickness below horizontal arm
    hole_diameter=8.0,  # through hole diameter
    chamfer_size=1.0  # small chamfer on outer edges
)

result = LBracket(cq.Workplane("XY"), measures).model