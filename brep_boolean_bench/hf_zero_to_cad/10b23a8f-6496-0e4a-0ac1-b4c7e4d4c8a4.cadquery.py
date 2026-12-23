import cadquery as cq

# Parameters
bracket_length = 80.0
bracket_width = 50.0
bracket_thickness = 8.0
rib_height = 3.0
rib_thickness = 5.0
hole_diameter = 4.5
hole_spacing = 30.0
hole_offset = 15.0
edge_chamfer = 1.0
spline_amplitude = 5.0
spline_frequency = 5

class MotorBracket:
    def __init__(self):
        pass
    def _base_profile(self):
        spline_points = []
        step = bracket_length / (spline_frequency + 1)
        for i in range(1, spline_frequency + 1):
            x = -bracket_length/2 + i * step
            y = bracket_width/2 + (spline_amplitude if i % 2 == 1 else -spline_amplitude)
            spline_points.append((x, y))
        wp = cq.Workplane('XY')
        profile = (
            wp
            .moveTo(-bracket_length/2, -bracket_width/2)
            .lineTo(bracket_length/2, -bracket_width/2)
            .lineTo(bracket_length/2, bracket_width/2)
            .spline(spline_points)
            .lineTo(-bracket_length/2, -bracket_width/2)
            .close()
        )
        return profile
    def _extrude_base(self, profile):
        return profile.extrude(bracket_thickness)
    def _add_ribs(self, solid):
        rib_center_y = -bracket_width/4
        rib_extrude = bracket_thickness + 0.2
        embed_depth = 0.1
        rib1 = (
            cq.Workplane('XY')
            .center(-bracket_length/4, rib_center_y)
            .rect(rib_thickness, rib_height)
            .extrude(rib_extrude)
            .translate((0, 0, -embed_depth))
        )
        rib2 = (
            cq.Workplane('XY')
            .center(bracket_length/4, rib_center_y)
            .rect(rib_thickness, rib_height)
            .extrude(rib_extrude)
            .translate((0, 0, -embed_depth))
        )
        return solid.union(rib1).union(rib2)
    def _drill_holes(self, solid):
        offset_x = -bracket_length/2 - 0.5
        wp = cq.Workplane('YZ').transformed(offset=(offset_x, 0, 0))
        points = [
            (-bracket_width/2 + hole_offset + i * hole_spacing, bracket_thickness/2)
            for i in range(3)
        ]
        holes = wp.pushPoints(points).circle(hole_diameter/2).extrude(bracket_length + 1.0)
        return solid.cut(holes)
    def _apply_chamfer(self, solid):
        try:
            return solid.edges().chamfer(edge_chamfer)
        except Exception:
            return solid
    def build(self):
        profile = self._base_profile()
        solid = self._extrude_base(profile)
        solid = self._add_ribs(solid)
        solid = self._drill_holes(solid)
        solid = self._apply_chamfer(solid)
        return solid

result = MotorBracket().build()
