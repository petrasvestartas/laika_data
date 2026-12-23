import cadquery as cq
from types import SimpleNamespace as Measures

class WallMountBacker:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        profile = (
            cq.Workplane('XZ')
            .moveTo(m.inner_radius, 0)
            .lineTo(m.outer_radius, 0)
            .lineTo(m.outer_radius, m.thickness)
            .lineTo(m.inner_radius, m.thickness)
            .close()
        )
        solid = profile.revolve(360)
        solid = solid.chamfer(m.chamfer)
        solid = solid.faces('>Z').workplane().hole(m.central_bore_diameter)
        solid = (
            solid.faces('>Z')
                .workplane()
                .polarArray(radius=m.clearance_hole_radius, count=6, startAngle=0, angle=360)
                .hole(m.clearance_hole_diameter)
        )
        self.model = solid

measures = Measures(
    inner_radius=20,
    outer_radius=45,
    thickness=10,
    chamfer=1,
    central_bore_diameter=8,
    clearance_hole_diameter=3,
    clearance_hole_radius=30,
)

result = WallMountBacker(cq.Workplane('XY'), measures).model