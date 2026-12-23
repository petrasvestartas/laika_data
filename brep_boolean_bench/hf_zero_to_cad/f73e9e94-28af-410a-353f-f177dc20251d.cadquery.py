import cadquery as cq

plate_length = 80.0
plate_width = 60.0
plate_thickness = 8.0
loft_steps = 5
step_height = plate_thickness / loft_steps
length_increment = 5.0
width_increment = 3.0
hole_diameter = 5.0
hole_offset = 10.0
fillet_radius = 1.5
reinforcement_curve_radius = 20.0
reinforcement_thickness = 4.0

class ActuatorMountPlate:
    def __init__(self):
        self.length = plate_length
        self.width = plate_width
        self.thickness = plate_thickness
        self.steps = loft_steps
        self.step_h = step_height
        self.len_inc = length_increment
        self.wid_inc = width_increment
        self.hole_dia = hole_diameter
        self.hole_off = hole_offset
        self.fillet = fillet_radius
        self.reinf_radius = reinforcement_curve_radius
        self.reinf_thick = reinforcement_thickness

    def build_base(self):
        base = cq.Workplane("XY")
        base = base.rect(self.length, self.width)
        for i in range(1, self.steps):
            li = self.length + i * self.len_inc
            wi = self.width + i * self.wid_inc
            base = base.workplane(offset=i * self.step_h).rect(li, wi)
        result = base.loft(combine=True)
        return result

    def add_reinforcement(self, solid):
        rib = (
            cq.Workplane("XZ")
            .center(self.length / 2, 0)
            .circle(self.reinf_radius)
            .extrude(self.reinf_thick)
        )
        rib = rib.translate((0, 0, self.thickness))
        reinforced = solid.union(rib)
        return reinforced

    def add_holes(self, solid):
        pts = [
            (self.hole_off, self.hole_off),
            (self.length - self.hole_off, self.hole_off),
            (self.hole_off, self.width - self.hole_off),
            (self.length - self.hole_off, self.width - self.hole_off),
        ]
        drilled = (
            solid.faces(">Z")
            .workplane()
            .pushPoints(pts)
            .hole(self.hole_dia)
        )
        return drilled

    def apply_fillet(self, solid):
        return solid.edges().fillet(self.fillet)

    def model(self):
        part = self.build_base()
        part = self.add_reinforcement(part)
        part = self.add_holes(part)
        part = self.apply_fillet(part)
        return part

result = ActuatorMountPlate().model()
