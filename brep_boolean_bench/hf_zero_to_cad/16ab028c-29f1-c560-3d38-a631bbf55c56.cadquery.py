import cadquery as cq
from types import SimpleNamespace as Params

vertical_length = 80.0
horizontal_length = 60.0
thickness = 10.0
rib_height = 20.0
rib_thickness = 5.0
chamfer_size = 2.0
hole_diameter = 5.0
hole_spacing_vertical = 30.0
hole_offset_vertical = 20.0
hole_spacing_horizontal = 20.0
hole_offset_horizontal = 12.0

measures = Params(
    vertical_length=vertical_length,
    horizontal_length=horizontal_length,
    thickness=thickness,
    rib_height=rib_height,
    rib_thickness=rib_thickness,
    chamfer_size=chamfer_size,
    hole_diameter=hole_diameter,
    hole_spacing_vertical=hole_spacing_vertical,
    hole_offset_vertical=hole_offset_vertical,
    hole_spacing_horizontal=hole_spacing_horizontal,
    hole_offset_horizontal=hole_offset_horizontal,
)

class LBracket:
    def __init__(self, wp, measures):
        self.model = wp
        self.measures = measures
        self.build()
    def build(self):
        p = self.measures
        profile = (
            cq.Workplane('XY')
            .moveTo(0, 0)
            .lineTo(p.thickness, 0)
            .lineTo(p.thickness, p.vertical_length)
            .lineTo(p.horizontal_length, p.vertical_length)
            .lineTo(p.horizontal_length, p.thickness)
            .lineTo(p.thickness, p.thickness)
            .lineTo(p.thickness, 0)
            .close()
        )
        base = profile.extrude(p.thickness)
        base = base.faces('>Z').edges().chamfer(p.chamfer_size)
        rib = (
            cq.Workplane('XY')
            .rect(p.rib_thickness, p.rib_height)
            .extrude(p.thickness)
            .translate((p.thickness, p.thickness, 0))
        )
        solid = base.union(rib)
        for i in range(2):
            y = p.hole_offset_vertical + i * p.hole_spacing_vertical
            solid = solid.faces('>Z').workplane().pushPoints([(p.thickness/2, y)]).hole(p.hole_diameter)
        for i in range(2):
            x = p.hole_offset_horizontal + i * p.hole_spacing_horizontal
            solid = solid.faces('>Z').workplane().pushPoints([(x, p.thickness/2)]).hole(p.hole_diameter)
        self.model = solid

result = LBracket(cq.Workplane('XY'), measures).model
