import cadquery as cq
from types import SimpleNamespace as Measures

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        profile = (
            cq.Workplane("XY")
            .moveTo(0, 0)
            .lineTo(0, m.vertical_height)
            .lineTo(m.step_width, m.vertical_height)
            .lineTo(m.step_width, m.vertical_height - m.step_height)
            .lineTo(m.horizontal_length, m.vertical_height - m.step_height)
            .lineTo(m.horizontal_length, 0)
            .close()
        )
        raw = profile.extrude(m.leg_thickness)
        chamfered = raw.faces(">Z or >X or >Y").edges().chamfer(m.chamfer_size)
        final = (
            chamfered.faces("<Z")
            .workplane(centerOption="CenterOfBoundBox")
            .pushPoints([
                (m.vertical_hole_x, m.vertical_hole_y_offset),
                (m.vertical_hole_x, -m.vertical_hole_y_offset),
            ])
            .hole(m.clearance_hole_diameter)
        )
        self.model = final

leg_thickness = 12.0
vertical_height = 60.0
horizontal_length = 80.0
step_width = 20.0
step_height = 15.0
clearance_hole_diameter = 4.5
vertical_hole_x = leg_thickness / 2
vertical_hole_y_offset = 20.0
chamfer_size = 4.0

measures = Measures(
    leg_thickness=leg_thickness,
    vertical_height=vertical_height,
    horizontal_length=horizontal_length,
    step_width=step_width,
    step_height=step_height,
    clearance_hole_diameter=clearance_hole_diameter,
    vertical_hole_x=vertical_hole_x,
    vertical_hole_y_offset=vertical_hole_y_offset,
    chamfer_size=chamfer_size,
)

result = LBracket(cq.Workplane("XY"), measures).model