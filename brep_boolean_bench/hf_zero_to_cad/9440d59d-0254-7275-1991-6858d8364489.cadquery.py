import cadquery as cq
from types import SimpleNamespace as Measures

vertical_leg_height = 80.0
vertical_leg_width = 12.0
horizontal_leg_length = 60.0
horizontal_leg_thickness = 12.0
bracket_thickness = 8.0
rib_height = 6.0
rib_width = 4.0
rib_spacing = 8.0
rib_thickness = 3.0
hole_diameter = 5.0
hole_spacing = 12.0
hole_count = 5
fillet_radius = 2.0
cutout_width = 6.0
cutout_height = 20.0
pocket_width = 8.0
pocket_height = 30.0
pocket_depth = 4.0
chamfer_distance = 0.5

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        base = (
            cq.Workplane("XY")
            .polyline([
                (0, 0),
                (m.vertical_leg_width, 0),
                (m.vertical_leg_width, m.vertical_leg_height),
                (m.vertical_leg_width + m.horizontal_leg_length, m.vertical_leg_height),
                (m.vertical_leg_width + m.horizontal_leg_length, m.vertical_leg_height - m.horizontal_leg_thickness),
                (m.vertical_leg_width, m.vertical_leg_height - m.horizontal_leg_thickness),
                (m.vertical_leg_width, 0)
            ])
            .close()
        )
        solid = base.extrude(m.bracket_thickness)
        solid = solid.edges("|Z and <X and <Y").fillet(m.fillet_radius)
        rib = (
            cq.Workplane("XY")
            .rect(m.rib_width, m.rib_height)
            .extrude(m.rib_thickness)
        )
        num_ribs = int((m.horizontal_leg_length - m.rib_width) // (m.rib_width + m.rib_spacing)) + 1
        solid = (
            solid.faces(">Y")
            .workplane()
            .center(m.vertical_leg_width + m.rib_width/2, m.vertical_leg_height - m.horizontal_leg_thickness/2)
            .rarray(m.rib_width + m.rib_spacing, 0, num_ribs, 1)
            .add(rib)
        )
        solid = (
            solid.faces("<X")
            .workplane()
            .center(0, m.vertical_leg_height/2)
            .rarray(0, m.hole_spacing, 1, m.hole_count)
            .hole(m.hole_diameter)
        )
        solid = (
            solid.faces("<X")
            .workplane()
            .center(0, m.vertical_leg_height*0.25)
            .rect(m.cutout_width, m.cutout_height)
            .cutBlind(-m.bracket_thickness)
        )
        solid = (
            solid.faces(">X")
            .workplane()
            .center(m.vertical_leg_height/2, 0)
            .rect(m.pocket_width, m.pocket_height)
            .cutBlind(-m.pocket_depth)
        )
        solid = solid.edges("|Z and >X").chamfer(m.chamfer_distance)
        self.model = solid

measures = Measures(
    vertical_leg_height=vertical_leg_height,
    vertical_leg_width=vertical_leg_width,
    horizontal_leg_length=horizontal_leg_length,
    horizontal_leg_thickness=horizontal_leg_thickness,
    bracket_thickness=bracket_thickness,
    rib_height=rib_height,
    rib_width=rib_width,
    rib_spacing=rib_spacing,
    rib_thickness=rib_thickness,
    hole_diameter=hole_diameter,
    hole_spacing=hole_spacing,
    hole_count=hole_count,
    fillet_radius=fillet_radius,
    cutout_width=cutout_width,
    cutout_height=cutout_height,
    pocket_width=pocket_width,
    pocket_height=pocket_height,
    pocket_depth=pocket_depth,
    chamfer_distance=chamfer_distance,
)

bracket = LBracket(cq.Workplane("XY"), measures)
result = bracket.model
