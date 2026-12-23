
import cadquery as cq

# Parameter definitions
leg_thickness = 10.0
vertical_leg_length = 60.0
horizontal_leg_length = 80.0
bracket_thickness_z = 8.0
boss_diameter = 15.0
boss_depth = 5.0
boss_offset_from_top = 30.0
through_hole_diameter = 6.0
through_hole_offset_from_inner_corner = 20.0
chamfer_distance = 1.0

class LMountBracket:
    def __init__(self):
        self.model = None
        self.build()

    def build(self):
        # Sketch L profile on XY plane
        profile = (
            cq.Workplane("XY")
            .polyline([
                (0, 0),
                (horizontal_leg_length, 0),
                (horizontal_leg_length, leg_thickness),
                (leg_thickness, leg_thickness),
                (leg_thickness, vertical_leg_length),
                (0, vertical_leg_length),
            ])
            .close()
        )
        # Extrude to give bracket depth (Z direction)
        base = profile.extrude(bracket_thickness_z)

        # Recessed cylindrical pocket on inner face of vertical leg (X negative direction)
        boss_center_y = vertical_leg_length - boss_offset_from_top
        base = (
            base
            .faces("<X")
            .workplane()
            .center(0, boss_center_y)
            .circle(boss_diameter / 2)
            .cutBlind(boss_depth)
        )

        # Through hole in horizontal leg
        base = (
            base
            .faces("<Y")
            .workplane()
            .center(through_hole_offset_from_inner_corner, 0)
            .hole(through_hole_diameter)
        )

        # Chamfer exterior vertical edges for safety
        base = base.edges("|Z").chamfer(chamfer_distance)
        self.model = base

def create_part():
    part = LMountBracket()
    return part.model

result = create_part()
