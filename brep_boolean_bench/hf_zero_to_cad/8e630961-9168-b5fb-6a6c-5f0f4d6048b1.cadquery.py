import cadquery as cq
from types import SimpleNamespace as Measures

plate_width = 80.0
plate_height = 60.0
plate_thickness = 8.0
gusset_width = 20.0
gusset_height = 30.0
hole_diameter = 8.0
hole_spacing = 20.0
chamfer_size = 0.5

measures = Measures(
    plate_width=plate_width,
    plate_height=plate_height,
    plate_thickness=plate_thickness,
    gusset_width=gusset_width,
    gusset_height=gusset_height,
    hole_diameter=hole_diameter,
    hole_spacing=hole_spacing,
    chamfer_size=chamfer_size,
)

class WallMountSupportPlate:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        plate_solid = (
            self.workplane.rect(m.plate_width, m.plate_height)
                .extrude(m.plate_thickness)
                .edges()
                .chamfer(m.chamfer_size)
        )
        half_gusset_h = m.gusset_height/2
        gusset = (
            self.workplane
            .polyline([
                (m.plate_width/2, -half_gusset_h),
                (m.plate_width/2 + m.gusset_width, -half_gusset_h),
                (m.plate_width/2 + m.gusset_width, half_gusset_h),
                (m.plate_width/2, half_gusset_h)
            ])
            .close()
            .extrude(m.plate_thickness)
        )
        base = plate_solid.union(gusset)
        hole_points = [
            (0, 0),
            (m.hole_spacing, 0),
            (-m.hole_spacing, 0),
            (0, m.hole_spacing),
            (0, -m.hole_spacing)
        ]
        self.model = (
            base.faces(">Z").workplane()
                .pushPoints(hole_points)
                .hole(m.hole_diameter)
        )

part = WallMountSupportPlate(cq.Workplane('XY'), measures)
result = part.model