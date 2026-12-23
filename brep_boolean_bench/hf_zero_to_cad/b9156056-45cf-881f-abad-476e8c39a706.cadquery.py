import cadquery as cq
from types import SimpleNamespace as Measures
vertical_height = 80.0
vertical_thickness = 8.0
horizontal_length = 100.0
horizontal_thickness = 8.0
bracket_thickness = 6.0
rib_height = 4.0
rib_width = 4.0
clearance_hole_diameter = 6.0
mount_hole_diameter = 4.0
mount_hole_spacing_y = 30.0
mount_hole_spacing_z = 20.0
chamfer = 0.5
class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        vertical_leg = (
            cq.Workplane("XY")
            .center(m.vertical_thickness/2, m.vertical_height/2)
            .rect(m.vertical_thickness, m.vertical_height)
            .extrude(m.bracket_thickness)
        )
        horizontal_leg = (
            cq.Workplane("XY")
            .center(m.horizontal_length/2, m.horizontal_thickness/2)
            .rect(m.horizontal_length, m.horizontal_thickness)
            .extrude(m.bracket_thickness)
        )
        base = vertical_leg.union(horizontal_leg)
        rib = (
            base.faces(">Z")
            .workplane()
            .center(m.horizontal_length/2, m.horizontal_thickness/2)
            .rect(m.rib_width, m.horizontal_length - m.vertical_thickness)
            .extrude(m.rib_height)
        )
        unified = base.union(rib)
        with_hole = (
            unified.faces(">X")
            .workplane()
            .center(m.vertical_height/2, m.bracket_thickness/2)
            .hole(m.clearance_hole_diameter)
        )
        pattern = (
            with_hole.faces(">X")
            .workplane()
            .rarray(m.mount_hole_spacing_y, m.mount_hole_spacing_z, 2, 2, center=True)
            .hole(m.mount_hole_diameter)
        )
        self.model = pattern.edges("|Z").chamfer(m.chamfer)
measures = Measures(
    vertical_height=vertical_height,
    vertical_thickness=vertical_thickness,
    horizontal_length=horizontal_length,
    horizontal_thickness=horizontal_thickness,
    bracket_thickness=bracket_thickness,
    rib_height=rib_height,
    rib_width=rib_width,
    clearance_hole_diameter=clearance_hole_diameter,
    mount_hole_diameter=mount_hole_diameter,
    mount_hole_spacing_y=mount_hole_spacing_y,
    mount_hole_spacing_z=mount_hole_spacing_z,
    chamfer=chamfer,
)
result = LBracket(cq.Workplane("XY"), measures).model
