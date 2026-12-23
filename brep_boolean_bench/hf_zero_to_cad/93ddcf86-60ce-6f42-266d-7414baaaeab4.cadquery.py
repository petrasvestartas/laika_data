import cadquery as cq

root_height = 60.0
root_base_width = 30.0
root_top_width = 15.0
extrude_thickness = 10.0
fillet_radius = 0.5
shell_thickness = 1.0
bolt_hole_diameter = 4.0
bolt_hole_spacing = 20.0
bolt_hole_count = 2
rib_width = 5.0
rib_height = 20.0
rib_depth = 2.0
chamfer_distance = 0.5

class TurbineBladeRoot:
    def __init__(self):
        self.root_height = root_height
        self.root_base_width = root_base_width
        self.root_top_width = root_top_width
        self.extrude_thickness = extrude_thickness
        self.fillet_radius = fillet_radius
        self.shell_thickness = shell_thickness
        self.bolt_hole_diameter = bolt_hole_diameter
        self.bolt_hole_spacing = bolt_hole_spacing
        self.bolt_hole_count = bolt_hole_count
        self.rib_width = rib_width
        self.rib_height = rib_height
        self.rib_depth = rib_depth
        self.chamfer_distance = chamfer_distance

    def base_profile(self):
        half_base = self.root_base_width / 2.0
        half_top = self.root_top_width / 2.0
        h = self.root_height
        wp = cq.Workplane("XY")
        wp = wp.moveTo(0, 0)
        wp = wp.lineTo(half_base, 0)
        wp = wp.lineTo(half_top, h)
        wp = wp.lineTo(0, h)
        wp = wp.close()
        return wp

    def extrude_base(self, wp):
        return wp.extrude(self.extrude_thickness)

    def apply_fillet(self, solid):
        return solid.edges("|Z").fillet(self.fillet_radius)

    def apply_shell(self, solid):
        return solid.shell(self.shell_thickness)

    def add_side_rib(self, solid):
        side_face = solid.faces(">Y")
        rib = side_face.workplane().rect(self.rib_width, self.rib_height).extrude(self.rib_depth)
        return solid.union(rib)

    def add_bolt_holes(self, solid):
        base_face = solid.faces("<Z")
        spacing = self.bolt_hole_spacing
        count = self.bolt_hole_count
        positions = []
        start = -spacing * (count - 1) / 2.0
        for i in range(count):
            positions.append((start + i * spacing, 0))
        return base_face.workplane().pushPoints(positions).hole(self.bolt_hole_diameter)

    def apply_chamfer(self, solid):
        return solid.edges("<<Z").chamfer(self.chamfer_distance)

    def build(self):
        wp = self.base_profile()
        solid = self.extrude_base(wp)
        solid = self.apply_fillet(solid)
        solid = self.apply_shell(solid)
        solid = self.add_side_rib(solid)
        solid = self.add_bolt_holes(solid)
        solid = self.apply_chamfer(solid)
        return solid

result = TurbineBladeRoot().build()
