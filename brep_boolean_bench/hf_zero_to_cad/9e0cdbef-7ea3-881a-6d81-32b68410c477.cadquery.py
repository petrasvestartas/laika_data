
import cadquery as cq

class LBracketMeasures:
    def __init__(self):
        self.leg_horizontal = 80.0
        self.leg_vertical = 60.0
        self.thickness = 8.0
        self.width = 12.0
        self.gusset_thickness = 4.0
        self.hole_diameter = 5.0
        self.countersink_diameter = 9.0
        self.countersink_depth = 3.0
        self.hole_spacing = 30.0
        self.inner_fillet_radius = 2.0
        self.cutout_width = 20.0
        self.cutout_height = 15.0

class PressedLBracket:
    def __init__(self, measures):
        self.measures = measures
        self.model = cq.Workplane('XY')
        self.build()

    def build(self):
        m = self.measures
        base = (
            self.model
            .polyline([
                (0, 0),
                (m.leg_horizontal, 0),
                (m.leg_horizontal, m.thickness),
                (m.thickness, m.thickness),
                (m.thickness, m.leg_vertical + m.thickness),
                (0, m.leg_vertical + m.thickness)
            ])
            .close()
            .extrude(m.width)
        )
        base = (
            base
            .faces('>Y')
            .workplane(centerOption='CenterOfBoundBox')
            .center(-(m.thickness/2 - m.cutout_width/2), m.thickness + m.cutout_height/2)
            .rect(m.cutout_width, m.cutout_height)
            .cutBlind(-m.width)
        )
        base = (
            base
            .edges('|Z')
            .fillet(m.inner_fillet_radius)
        )
        base = (
            base
            .faces('>Z')
            .workplane()
            .center(m.leg_horizontal/2 - m.hole_spacing/2, m.thickness/2)
            .cboreHole(m.hole_diameter, m.countersink_diameter, m.countersink_depth)
            .center(m.hole_spacing, 0)
            .cboreHole(m.hole_diameter, m.countersink_diameter, m.countersink_depth)
        )
        base = (
            base
            .faces('>X')
            .workplane(centerOption='CenterOfBoundBox')
            .moveTo(0, -(m.leg_vertical + m.thickness)/2)
            .line(m.gusset_thickness, 0)
            .line(0, m.leg_vertical + m.thickness)
            .close()
            .extrude(-m.gusset_thickness)
        )
        base = (
            base
            .faces('>Y')
            .workplane(centerOption='CenterOfBoundBox')
            .moveTo(-(m.leg_horizontal + m.thickness)/2, 0)
            .line(0, m.gusset_thickness)
            .line(m.leg_horizontal + m.thickness, 0)
            .close()
            .extrude(-m.gusset_thickness)
        )
        self.model = base

measures = LBracketMeasures()
part = PressedLBracket(measures)
result = part.model
