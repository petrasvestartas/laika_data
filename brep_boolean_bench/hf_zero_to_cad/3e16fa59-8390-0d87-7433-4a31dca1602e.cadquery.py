import cadquery as cq

class Measures:
    def __init__(self):
        self.short_leg = 60.0
        self.long_leg = 80.0
        self.leg_width = 20.0
        self.thickness = 10.0
        self.rib_width = 15.0
        self.rib_height = 5.0
        self.chamfer = 2.0
        self.hole_diameter = 5.0
        self.hole_depth = 12.0
        self.hole_offset = 20.0
        self.hole_spacing = 30.0
        self.laser_etch_depth = 0.5
        self.laser_text = "LBRKT"
        self.laser_fontsize = 12.0

class LBracket:
    def __init__(self, workplane, measures):
        self.measures = measures
        self.model = workplane
        self.build()

    def build(self):
        m = self.measures
        # Vertical leg (long side)
        vertical = (
            cq.Workplane("XY")
            .box(m.thickness, m.leg_width, m.long_leg)
        )
        # Horizontal leg (short side)
        horizontal = (
            cq.Workplane("XY")
            .box(m.thickness, m.short_leg, m.leg_width)
            .translate((0, m.short_leg/2, m.leg_width/2))
        )
        base = vertical.union(horizontal)
        # Shift so inner corner aligns with X=0 plane
        base = base.translate((m.thickness/2, 0, 0))
        # Rib reinforcement on inner corner, extending outward in +X
        rib = (
            cq.Workplane("XY")
            .box(m.rib_height, m.rib_width, m.rib_width)
            .translate((m.rib_height/2, m.rib_width/2, m.rib_width/2))
        )
        part = base.union(rib)
        # Blind holes on the outer +Y face of the long side
        hole_pts = [
            (m.thickness/2, m.hole_offset),
            (m.thickness/2, m.hole_offset + m.hole_spacing)
        ]
        part = (
            part
            .faces(">Y")
            .workplane()
            .pushPoints(hole_pts)
            .hole(m.hole_diameter, depth=m.hole_depth)
        )
        # Laser etched text on the same +Y face, centered
        part = (
            part
            .faces(">Y")
            .workplane()
            .center(m.thickness/2, m.long_leg/2)
            .text(m.laser_text, fontsize=m.laser_fontsize, distance=m.laser_etch_depth, cut=True)
        )
        # Apply 45° chamfer on all external edges
        part = part.edges().chamfer(m.chamfer)
        self.model = part

measures = Measures()
result = LBracket(cq.Workplane("XY"), measures).model
