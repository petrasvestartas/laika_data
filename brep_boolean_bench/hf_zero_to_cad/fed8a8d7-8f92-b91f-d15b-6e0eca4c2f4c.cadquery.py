import cadquery as cq
from types import SimpleNamespace as Measures

class RevolvedLBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        base = (
            cq.Workplane('XZ')
            .center(m.inner_radius + m.wall_thickness / 2, 0)
            .rect(m.wall_thickness, m.bracket_height, centered=False)
            .revolve(90)
        )
        rib = (
            base.faces('>X')
            .workplane()
            .center(0, m.rib_offset_z)
            .rect(m.rib_width, m.rib_height, centered=False)
            .extrude(m.rib_thickness)
        )
        with_rib = base.union(rib)
        holes = (
            with_rib.faces('<X')
            .workplane()
            .pushPoints([
                (0, m.hole_start_z),
                (0, m.hole_start_z + m.hole_spacing)
            ])
            .hole(m.hole_diameter)
        )
        result = holes.faces('<X').edges().chamfer(m.chamfer)
        self.model = result

measures = Measures(
    inner_radius=20.0,
    wall_thickness=5.0,
    bracket_height=70.0,
    rib_width=4.0,
    rib_height=30.0,
    rib_thickness=6.0,
    rib_offset_z=20.0,
    hole_diameter=6.0,
    hole_spacing=30.0,
    hole_start_z=25.0,
    chamfer=0.8,
)

result = RevolvedLBracket(cq.Workplane('XY'), measures).model
