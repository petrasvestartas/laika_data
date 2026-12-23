import cadquery as cq
from types import SimpleNamespace as Measures

class RevolvedSocketSleeve:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.m = measures
        self.build()

    def build(self):
        m = self.m
        outer_r = m.outer_diameter / 2.0
        inner_r = m.inner_diameter / 2.0
        sleeve_len = m.sleeve_length
        shoulder_h = m.shoulder_height
        fillet_r = m.base_fillet_radius
        profile = (
            cq.Workplane("XZ")
            .moveTo(outer_r, 0)
            .lineTo(outer_r, sleeve_len - shoulder_h)
            .threePointArc((outer_r, sleeve_len - shoulder_h + fillet_r), (inner_r + fillet_r, sleeve_len - shoulder_h + fillet_r))
            .lineTo(inner_r + fillet_r, sleeve_len)
            .lineTo(inner_r, sleeve_len)
            .lineTo(inner_r, 0)
            .close()
        )
        sleeve = profile.revolve()
        sleeve = sleeve.faces("<Z").edges().fillet(fillet_r)
        flange_base = (
            cq.Workplane("XY")
            .box(m.flange_width, m.flange_depth, m.flange_thickness)
            .translate((0, 0, sleeve_len + m.flange_thickness / 2.0))
        )
        half_pitch = m.bolt_hole_pitch / 2.0
        hole_pts = [(-half_pitch, -half_pitch), (half_pitch, -half_pitch), (-half_pitch, half_pitch), (half_pitch, half_pitch)]
        flange = (
            flange_base.faces(">Z")
            .workplane()
            .pushPoints(hole_pts)
            .hole(m.bolt_hole_diameter)
        )
        self.model = sleeve.union(flange)

measures = Measures(
    outer_diameter=80.0,
    inner_diameter=60.0,
    sleeve_length=70.0,
    shoulder_height=10.0,
    base_fillet_radius=2.0,
    flange_width=100.0,
    flange_depth=20.0,
    flange_thickness=5.0,
    bolt_hole_diameter=5.0,
    bolt_hole_pitch=30.0
)

result = RevolvedSocketSleeve(cq.Workplane("XY"), measures).model