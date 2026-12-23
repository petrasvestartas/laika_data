
import cadquery as cq

class Measures:
    def __init__(self, **kwargs):
        for k, v in kwargs.items():
            setattr(self, k, v)

class LBracketMount:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        vertical = (
            cq.Workplane("XY")
            .rect(m.leg_thickness, m.leg_height)
            .extrude(m.leg_width)
            .faces(">Y")
            .workplane(centerOption='CenterOfBoundBox')
            .rect(m.hole_pattern_spacing_x, m.hole_pattern_spacing_y, forConstruction=True)
            .vertices()
            .cboreHole(m.hole_diameter, m.cbore_diameter, m.cbore_depth)
        )
        horizontal = (
            cq.Workplane("XY")
            .transformed(offset=(0, m.leg_height/2 - m.leg_thickness/2, 0))
            .rect(m.leg_length, m.leg_thickness)
            .extrude(m.leg_width)
        )
        bracket = vertical.union(horizontal)
        bracket = (
            bracket
            .faces(">Z")
            .workplane(centerOption='CenterOfBoundBox')
            .rect(m.pocket_width, m.pocket_length)
            .cutBlind(m.pocket_depth)
        )
        bracket = bracket.edges("|Z").chamfer(m.chamfer_size)
        self.model = bracket

measures = Measures(
    leg_width = 8.0,
    leg_thickness = 20.0,
    leg_height = 70.0,
    leg_length = 70.0,
    hole_diameter = 5.0,
    cbore_diameter = 7.5,
    cbore_depth = 2.0,
    hole_pattern_spacing_x = 12.0,
    hole_pattern_spacing_y = 20.0,
    pocket_width = 30.0,
    pocket_length = 50.0,
    pocket_depth = 6.0,
    chamfer_size = 2.0
)

result = LBracketMount(cq.Workplane('XY'), measures).model
