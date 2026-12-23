import cadquery as cq
from types import SimpleNamespace as Measures

frame_width = 80.0
frame_height = 60.0
frame_thickness = 5.0
rib_inset = 5.0
rib_height = 2.0
hole_diameter = 3.0
hole_spacing_x = 20.0
hole_spacing_y = 20.0
hole_rows = 3
hole_cols = 3
corner_fillet_radius = 0.3

class WallMountFrame:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        base = (
            cq.Workplane("XY")
            .rect(m.base.width, m.base.height)
            .extrude(m.base.thickness)
        )
        rib = (
            cq.Workplane("XY")
            .rect(m.base.width - 2*m.rib.inset, m.base.height - 2*m.rib.inset)
            .extrude(m.rib.height)
            .translate((0, 0, m.base.thickness))
        )
        part = base.union(rib)
        # add patterned holes on top face
        part = (
            part.faces(">Z")
            .workplane()
            .center(- (m.hole.cols-1)*m.hole.spacing_x/2, - (m.hole.rows-1)*m.hole.spacing_y/2)
            .rarray(m.hole.spacing_x, m.hole.spacing_y, m.hole.cols, m.hole.rows)
            .hole(m.hole.diameter)
        )
        part = part.edges().fillet(m.corner.fillet_radius)
        self.model = part

measures = Measures(
    base = Measures(
        width = frame_width,
        height = frame_height,
        thickness = frame_thickness,
    ),
    rib = Measures(
        inset = rib_inset,
        height = rib_height,
    ),
    hole = Measures(
        diameter = hole_diameter,
        spacing_x = hole_spacing_x,
        spacing_y = hole_spacing_y,
        rows = hole_rows,
        cols = hole_cols,
    ),
    corner = Measures(
        fillet_radius = corner_fillet_radius,
    ),
)

result = WallMountFrame(cq.Workplane("XY"), measures).model