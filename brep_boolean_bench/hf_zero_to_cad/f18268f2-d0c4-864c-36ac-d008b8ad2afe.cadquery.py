import cadquery as cq

# Parameters
outer_radius = 50.0
shell_thickness = 5.0
inner_radius = outer_radius - shell_thickness
bearing_radius = 12.0
bearing_height = 8.0
split_angle_deg = 20.0
chamfer_distance = 1.0
mount_hole_diameter = 4.0
mount_hole_offset = 30.0

class BallJointHousing:
    def __init__(self):
        self.result = None
        self.build()
    def build(self):
        shell = self.make_shell()
        shell = self.cut_bearing_cavity(shell)
        shell = self.apply_split(shell)
        self.result = shell
    def make_shell(self):
        outer_profile = (
            cq.Workplane("XY")
            .moveTo(0, inner_radius)
            .lineTo(0, outer_radius)
            .threePointArc((outer_radius, outer_radius/2), (outer_radius, 0))
            .lineTo(0, 0)
            .close()
        )
        outer_solid = outer_profile.revolve(180)
        inner_profile = (
            cq.Workplane("XY")
            .moveTo(0, 0)
            .lineTo(0, inner_radius)
            .threePointArc((inner_radius, inner_radius/2), (inner_radius, 0))
            .lineTo(0, 0)
            .close()
        )
        inner_solid = inner_profile.revolve(180)
        shell = outer_solid.cut(inner_solid)
        # Chamfer the opening edge (the outer rim)
        shell = shell.edges("<<Z").chamfer(chamfer_distance)
        return shell
    def cut_bearing_cavity(self, solid):
        cavity = (
            cq.Workplane("XY")
            .center(0, 0)
            .circle(bearing_radius)
            .extrude(-bearing_height)
        )
        solid = solid.cut(cavity)
        return solid
    def apply_split(self, solid):
        # Rotate part so split plane aligns with XY, split, rotate back
        half_angle = split_angle_deg / 2.0
        rotated = solid.rotate((0, 0, 0), (0, 0, 1), half_angle)
        split_parts = rotated.split(keepBottom=False, keepTop=True)
        # Rotate the split result back
        result = split_parts.rotate((0, 0, 0), (0, 0, 1), -half_angle)
        return result

result = BallJointHousing().result
