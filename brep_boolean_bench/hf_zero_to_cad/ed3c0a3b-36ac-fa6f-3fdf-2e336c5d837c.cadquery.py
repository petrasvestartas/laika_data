import cadquery as cq

overall_width = 80.0
overall_depth = 60.0
overall_thickness = 20.0
pocket_top_width = 60.0
pocket_top_depth = 45.0
pocket_inner_indent_diameter = 12.0
pocket_bottom_diameter = 10.0
pocket_offset = 1.0
chamfer_distance = 0.8
mount_hole_diameter = 5.0
mount_hole_offset = 10.0
rib_thickness = 4.0
rib_height = 4.0
rib_spacing = 12.0
rib_depth = 8.0

class LoftedPocketPlate:
    def __init__(self):
        self.base = None
        self.pocket = None
    def build_base(self):
        self.base = cq.Workplane("XY").box(overall_width, overall_depth, overall_thickness)
        return self
    def build_pocket(self):
        half_thick = overall_thickness / 2.0
        top_z = half_thick - pocket_offset
        bottom_z = -half_thick + pocket_offset
        self.pocket = (
            cq.Workplane("XY")
            .workplane(offset=top_z)
            .rect(pocket_top_width, pocket_top_depth)
            .wire()
            .circle(pocket_inner_indent_diameter / 2.0)
            .wire()
            .workplane(offset=bottom_z - top_z)
            .circle(pocket_bottom_diameter / 2.0)
            .wire()
            .loft(combine=False)
        )
        return self
    def apply_pocket(self):
        self.base = self.base.cut(self.pocket)
        return self
    def add_mounting_holes(self):
        positions = [
            (mount_hole_offset, mount_hole_offset),
            (-mount_hole_offset, mount_hole_offset),
            (-mount_hole_offset, -mount_hole_offset),
            (mount_hole_offset, -mount_hole_offset),
        ]
        for x, y in positions:
            self.base = self.base.faces(">Z").workplane().center(x, y).hole(mount_hole_diameter)
        return self
    def add_ribs(self):
        x_start = -overall_width/2 + rib_spacing
        while x_start < overall_width/2:
            rib = (
                self.base.faces(">Z").workplane()
                .center(x_start, 0)
                .rect(rib_thickness, rib_depth)
                .extrude(-rib_height)
            )
            self.base = self.base.union(rib)
            x_start += rib_spacing
        return self
    def add_chamfers(self):
        self.base = self.base.edges("|Z").chamfer(chamfer_distance)
        return self
    def build(self):
        return (self.build_base()
                .build_pocket()
                .apply_pocket()
                .add_mounting_holes()
                .add_ribs()
                .add_chamfers()
                .base)

result = LoftedPocketPlate().build()