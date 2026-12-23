import cadquery as cq
from cadquery import Plane

length = 80.0
width = 60.0
height = 30.0
wall_thickness = 3.0
slot_width = 20.0
slot_height = 12.0
flange_height = 10.0
flange_thickness = 4.0
mount_hole_diameter = 4.0
mount_hole_spacing = 20.0
chamfer_size = 1.0

class FanShroud:
    def __init__(self, length, width, height, wall_t, slot_w, slot_h, flange_h, flange_t, hole_d, hole_spacing, chamfer):
        self.length = length
        self.width = width
        self.height = height
        self.wall_t = wall_t
        self.slot_w = slot_w
        self.slot_h = slot_h
        self.flange_h = flange_h
        self.flange_t = flange_t
        self.hole_d = hole_d
        self.hole_spacing = hole_spacing
        self.chamfer = chamfer

    def _create_base(self):
        outer = cq.Workplane('XY').rect(self.width, self.height).extrude(self.wall_t)
        inner = cq.Workplane('XY').rect(self.width - 2 * self.wall_t, self.height - 2 * self.wall_t).extrude(self.wall_t)
        base = outer.cut(inner)
        slot = cq.Workplane('XY').rect(self.slot_w, self.slot_h).extrude(self.wall_t)
        slot = slot.translate((self.width/2 - self.wall_t/2, 0, 0))
        base = base.cut(slot)
        flange = cq.Workplane('XY').rect(self.width, self.flange_h).extrude(self.flange_t)
        flange = flange.translate((0, -self.height/2 + self.flange_h/2, 0))
        base = base.union(flange)
        return base

    def _add_mount_holes(self, solid):
        usable_width = self.width - 2 * self.wall_t
        num_holes = int((usable_width + self.hole_spacing) // self.hole_spacing)
        start_x = -usable_width/2 + self.hole_spacing/2
        for i in range(num_holes):
            x = start_x + i * self.hole_spacing
            hole = cq.Workplane('XY').circle(self.hole_d/2).extrude(self.wall_t + self.flange_t)
            hole = hole.translate((x, 0, 0))
            solid = solid.cut(hole)
        return solid

    def build(self):
        solid = self._create_base()
        solid = solid.edges('|Z').chamfer(self.chamfer)
        solid = self._add_mount_holes(solid)
        split_solids = solid.split(Plane.YZ)
        return split_solids

result = FanShroud(length, width, height, wall_thickness, slot_width, slot_height, flange_height, flange_thickness, mount_hole_diameter, mount_hole_spacing, chamfer_size).build()
