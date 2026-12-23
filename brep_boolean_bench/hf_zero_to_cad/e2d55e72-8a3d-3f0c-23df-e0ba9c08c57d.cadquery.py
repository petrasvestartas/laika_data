import cadquery as cq

inlet_radius = 15.0
outlet_side = 40.0
total_length = 80.0
steps = 8
step_height = total_length / steps
edge_chamfer = 0.5
thread_radius = 8.0
thread_pitch = 4.0
thread_length = 15.0
thread_start = 5.0
hole_diameter = 5.0
hole_pattern_radius = 20.0
rib_thickness = 3.0
rib_height = 12.0

class PumpHousing:
    def __init__(self):
        self.inlet_radius = inlet_radius
        self.outlet_side = outlet_side
        self.total_length = total_length
        self.steps = steps
        self.step_height = step_height
        self.edge_chamfer = edge_chamfer
        self.thread_radius = thread_radius
        self.thread_pitch = thread_pitch
        self.thread_length = thread_length
        self.thread_start = thread_start
        self.hole_diameter = hole_diameter
        self.hole_pattern_radius = hole_pattern_radius
        self.rib_thickness = rib_thickness
        self.rib_height = rib_height
        self.hole_positions = [
            (self.hole_pattern_radius, 0),
            (-self.hole_pattern_radius, 0),
            (0, self.hole_pattern_radius),
            (0, -self.hole_pattern_radius)
        ]
        self.thread_turns = self.thread_length / self.thread_pitch

    def build(self):
        builder = cq.Workplane("XY").circle(self.inlet_radius)
        for i in range(1, self.steps):
            side = self.inlet_radius * 2 + (self.outlet_side - self.inlet_radius * 2) * (i / self.steps)
            builder = builder.workplane(offset=self.step_height).rect(side, side)
        builder = builder.workplane(offset=self.step_height).rect(self.outlet_side, self.outlet_side)
        loft = builder.loft(combine=True)
        thread = cq.Workplane("XY").circle(self.thread_radius).twistExtrude(self.thread_length, self.thread_turns * 360)
        thread = thread.translate((0, 0, self.thread_start))
        loft = loft.union(thread)
        top_face = loft.faces(">Z")
        rib = top_face.workplane().rect(self.rib_thickness, self.rib_height).extrude(self.rib_thickness)
        loft = loft.union(rib)
        loft = loft.faces(">Z").workplane().pushPoints(self.hole_positions).hole(self.hole_diameter)
        loft = loft.faces(">Z").edges().chamfer(self.edge_chamfer)
        return loft

result = PumpHousing().build()
