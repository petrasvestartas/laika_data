import cadquery as cq

inlet_diameter = 40.0
outlet_width = 70.0
outlet_height = 30.0
housing_length = 80.0
wall_thickness = 4.0
fillet_radius = 2.0
thread_diameter = 10.0
pocket_depth = 10.0

class EGRValveHousing:
    def __init__(self):
        self.result = None
    def build(self):
        outer = (
            cq.Workplane("XY")
            .circle(inlet_diameter / 2)
            .workplane(offset=housing_length)
            .rect(outlet_width, outlet_height)
            .loft(combine=True)
        )
        outer = outer.edges(">Z").fillet(fillet_radius)
        inner = (
            cq.Workplane("XY")
            .circle((inlet_diameter / 2) - wall_thickness)
            .workplane(offset=housing_length)
            .rect(outlet_width - 2 * wall_thickness, outlet_height - 2 * wall_thickness)
            .loft(combine=True)
        )
        housing = outer.cut(inner)
        housing = (
            housing
            .faces(">Z")
            .workplane()
            .rect(outlet_width * 0.6, outlet_height * 0.4)
            .cutBlind(-pocket_depth)
        )
        hole_x = (outlet_width / 2) - wall_thickness - thread_diameter / 2 - 2.0
        housing = (
            housing
            .faces(">Y")
            .workplane()
            .center(hole_x, housing_length / 2)
            .hole(thread_diameter)
        )
        self.result = housing
        return housing

result = EGRValveHousing().build()
