import cadquery as cq

class Measures:
    def __init__(self,
                 vertical_length: float = 70.0,
                 horizontal_length: float = 80.0,
                 thickness: float = 10.0,
                 width: float = 12.0,
                 slot_width: float = 15.0,
                 slot_length: float = 30.0,
                 slot_offset: float = 10.0,
                 bolt_diameter: float = 8.0,
                 counterbore_diameter: float = 15.0,
                 counterbore_depth: float = 5.0,
                 chamfer: float = 2.0):
        self.vertical_length = vertical_length
        self.horizontal_length = horizontal_length
        self.thickness = thickness
        self.width = width
        self.slot_width = slot_width
        self.slot_length = slot_length
        self.slot_offset = slot_offset
        self.bolt_diameter = bolt_diameter
        self.counterbore_diameter = counterbore_diameter
        self.counterbore_depth = counterbore_depth
        self.chamfer = chamfer

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        profile = (
            cq.Workplane("XY")
            .polyline([
                (0, 0),
                (m.horizontal_length, 0),
                (m.horizontal_length, m.thickness),
                (m.thickness, m.thickness),
                (m.thickness, m.vertical_length + m.thickness),
                (0, m.vertical_length + m.thickness),
                (0, 0)
            ])
            .close()
        )
        self.model = (
            profile
            .extrude(m.width)
            .edges("|Z")
            .chamfer(m.chamfer)
        )
        # Slot on horizontal leg
        self.model = (
            self.model
            .faces(">Z")
            .workplane()
            .center(m.horizontal_length - m.slot_offset, m.thickness / 2)
            .rect(m.slot_width, m.slot_length)
            .cutBlind(m.width)
        )
        # Counterbore on vertical leg outer face
        self.model = (
            self.model
            .faces("<X")
            .workplane()
            .center(m.thickness / 2, m.thickness + m.vertical_length / 2)
            .cboreHole(m.bolt_diameter, m.counterbore_diameter, m.counterbore_depth)
        )

measures = Measures()
result = LBracket(cq.Workplane("XY"), measures).model
