import cadquery as cq
import math

# Parameters
outer_diameter = 40.0
height = 80.0
shell_thickness = 1.3
top_fillet_radius = 2.0
mount_hole_diameter = 5.0
mount_hole_circle_radius = outer_diameter/2 - 6.0
mount_hole_count = 6
base_height = 5.0
base_radius = 30.0
base_hole_diameter = 8.0
base_hole_count = 4
rib_width = 4.0
rib_thickness = 3.0
rib_height = 12.0

class CylindricalColumnShell:
    def __init__(self, outer_dia, h, thickness, fillet_r, hole_dia, hole_circle_r, hole_cnt,
                 base_h, base_r, base_hole_dia, base_hole_cnt, rib_w, rib_t, rib_h):
        self.outer_dia = outer_dia
        self.h = h
        self.thickness = thickness
        self.fillet_r = fillet_r
        self.hole_dia = hole_dia
        self.hole_circle_r = hole_circle_r
        self.hole_cnt = hole_cnt
        self.base_h = base_h
        self.base_r = base_r
        self.base_hole_dia = base_hole_dia
        self.base_hole_cnt = base_hole_cnt
        self.rib_w = rib_w
        self.rib_t = rib_t
        self.rib_h = rib_h

    def build_profile(self):
        r = self.outer_dia / 2.0
        wp = cq.Workplane('XZ')
        return (
            wp
            .moveTo(0, 0)
            .lineTo(r, 0)
            .lineTo(r, self.h - self.fillet_r)
            .threePointArc((r + self.fillet_r, self.h), (r, self.h))
            .lineTo(0, self.h)
            .close()
        )

    def create_base(self):
        # Base cylinder with mounting holes and ribs
        base = (
            cq.Workplane('XY')
            .circle(self.base_r)
            .extrude(self.base_h)
            .translate((0, 0, -self.base_h))
        )
        # Base holes in circular pattern
        points = []
        for i in range(self.base_hole_cnt):
            angle = 2 * math.pi * i / self.base_hole_cnt
            x = (self.base_r - 5) * math.cos(angle)
            y = (self.base_r - 5) * math.sin(angle)
            points.append((x, y))
        base = base.workplane(offset=0).pushPoints(points).hole(self.base_hole_dia)
        # Add four rectangular ribs at cardinal directions
        rib_profile = (
            cq.Workplane('XY')
            .rect(self.rib_w, self.rib_t)
            .extrude(self.rib_h)
            .translate((self.base_r - self.rib_w/2, 0, -self.base_h))
        )
        ribs = rib_profile
        for angle in [90, 180, 270]:
            ribs = ribs.union(rib_profile.rotate((0,0,0), (0,0,1), angle))
        base = base.union(ribs)
        return base

    def create(self):
        solid = self.build_profile().revolve()
        solid_fillet = solid.edges('>Z').fillet(self.fillet_r)
        shelled = solid_fillet.faces('|Z').shell(-self.thickness)
        # Attach base
        full_part = shelled.union(self.create_base())
        # Add top mounting holes on the closed top face
        top_face = full_part.faces('>Z')
        wp_top = top_face.workplane()
        points = []
        for i in range(self.hole_cnt):
            angle = 2 * math.pi * i / self.hole_cnt
            x = self.hole_circle_r * math.cos(angle)
            y = self.hole_circle_r * math.sin(angle)
            points.append((x, y))
        result = wp_top.pushPoints(points).hole(self.hole_dia)
        return result

column = CylindricalColumnShell(
    outer_diameter,
    height,
    shell_thickness,
    top_fillet_radius,
    mount_hole_diameter,
    mount_hole_circle_radius,
    mount_hole_count,
    base_height,
    base_radius,
    base_hole_diameter,
    base_hole_count,
    rib_width,
    rib_thickness,
    rib_height
)

result = column.create()
