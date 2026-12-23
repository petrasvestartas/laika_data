import cadquery as cq
from types import SimpleNamespace as Measures

support_length = 80.0
support_height = 40.0
support_thickness = 8.0
wall_thickness = 4.0
channel_width = 30.0
channel_depth = 20.0
channel_bottom_radius = 5.0
tab_width = 12.0
tab_height = 10.0
hole_diameter = 5.0
hole_spacing = 22.0
chamfer_dim = 1.0

class PipeSupport:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        pts = [
            (0, 0),
            (m.support_length, 0),
            (m.support_length, m.support_height),
            (0, m.support_height),
            (-m.tab_width, m.support_height/2 + m.tab_height/2),
            (-m.tab_width, m.support_height/2 - m.tab_height/2),
            (0, 0),
        ]
        base = (
            cq.Workplane("XY")
            .polyline(pts)
            .close()
            .extrude(m.support_thickness)
        )
        # Side rectangle solid for channel
        side_rect_solid = (
            cq.Workplane("XY")
            .center(0, 0)
            .rect(m.channel_width - 2*m.channel_bottom_radius, m.channel_depth - m.channel_bottom_radius)
            .extrude(m.support_thickness)
        )
        # Bottom semicircle solid for channel
        bottom_circle_solid = (
            cq.Workplane("XY")
            .center(0, -m.channel_bottom_radius)
            .circle(m.channel_bottom_radius)
            .extrude(m.support_thickness)
        )
        channel_solid = (
            side_rect_solid.union(bottom_circle_solid)
            .translate((0, m.support_height - m.channel_depth/2, 0))
        )
        solid = base.cut(channel_solid)
        holes = (
            solid.faces('>Y')
            .workplane(centerOption='CenterOfMass')
            .rarray(m.hole_spacing, 0, 3, 1)
            .hole(m.hole_diameter)
        )
        final = holes.edges('|Z').chamfer(m.chamfer_dim)
        self.model = final

measures = Measures(
    support_length = support_length,
    support_height = support_height,
    support_thickness = support_thickness,
    wall_thickness = wall_thickness,
    channel_width = channel_width,
    channel_depth = channel_depth,
    channel_bottom_radius = channel_bottom_radius,
    tab_width = tab_width,
    tab_height = tab_height,
    hole_diameter = hole_diameter,
    hole_spacing = hole_spacing,
    chamfer_dim = chamfer_dim,
)

pipe_support = PipeSupport(cq.Workplane('XY'), measures)
result = pipe_support.model