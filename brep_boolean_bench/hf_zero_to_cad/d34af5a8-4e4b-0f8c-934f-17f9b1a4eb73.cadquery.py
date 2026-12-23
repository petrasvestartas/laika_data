import cadquery as cq

# Parameters
body_length = 70.0
outer_radius_start = 15.0
outer_radius_end = 10.0
wall_thickness = 2.0
inlet_diameter = 5.0
inlet_offset_radius = outer_radius_start - wall_thickness/2
inlet_offset_z = 30.0
mount_hole_diameter = 4.0
mount_hole_circle_radius = 12.0
mount_hole_count = 4
chamfer_size = 0.5

class BrakeMasterCylinder:
    def __init__(self):
        self.body = None

    def build_profile(self):
        outer_pts = [
            (outer_radius_start, 0),
            (outer_radius_start - 1, 10),
            (outer_radius_start - 2, 25),
            (outer_radius_end + 1, 45),
            (outer_radius_end, body_length),
        ]
        inner_radius_start = outer_radius_start - wall_thickness
        inner_radius_end = outer_radius_end - wall_thickness
        wp = cq.Workplane("XZ")
        wp = wp.moveTo(outer_pts[0][0], outer_pts[0][1])
        wp = wp.spline(outer_pts[1:])
        wp = wp.lineTo(inner_radius_end, body_length)
        wp = wp.lineTo(inner_radius_start, 0)
        wp = wp.close()
        return wp

    def revolve_body(self, profile):
        return profile.revolve()

    def add_inlet(self, body):
        inlet_cyl = (
            cq.Workplane("XY")
            .center(inlet_offset_radius, 0)
            .cylinder(body_length, inlet_diameter / 2)
            .rotate((0, 0, 0), (0, 1, 0), 90)
            .translate((0, 0, inlet_offset_z))
        )
        body = body.cut(inlet_cyl)
        body = body.edges("<<Z").chamfer(chamfer_size)
        return body

    def add_mounting_holes(self, body):
        body = body.faces(">Z").workplane()
        body = body.circle(mount_hole_circle_radius)
        body = body.rarray(mount_hole_circle_radius * 2, 0, mount_hole_count, 1)
        body = body.hole(mount_hole_diameter)
        return body

    def build(self):
        profile = self.build_profile()
        body = self.revolve_body(profile)
        body = self.add_inlet(body)
        body = self.add_mounting_holes(body)
        self.body = body
        return body

result = BrakeMasterCylinder().build()
