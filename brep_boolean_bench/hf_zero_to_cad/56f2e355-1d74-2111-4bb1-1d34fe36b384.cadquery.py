import cadquery as cq

# Parameters
leg_length = 80.0
leg_width = 40.0
channel_width = 20.0
wall_thickness = 4.0
shell_thickness = 2.0
fillet_radius = 0.5
hole_diameter = 4.0
countersink_head_diameter = 8.0
countersink_angle = 82
hole_spacing = 20.0
hole_rows = 2
hole_columns = 3

class LChannel:
    def __init__(self):
        self.wp = cq.Workplane("XY")
    def base_profile(self):
        outer = (
            self.wp
            .rect(leg_length, leg_width)
            .extrude(wall_thickness)
        )
        cut = (
            cq.Workplane("XY")
            .transformed(offset=(leg_length - channel_width, leg_width - channel_width, 0))
            .rect(channel_width, channel_width)
            .extrude(wall_thickness)
        )
        return outer.cut(cut)
    def fillet_and_shell(self, solid):
        shelled = solid.shell(-shell_thickness)
        vertical_edges = shelled.edges("|Z")
        if vertical_edges.size():
            shelled = vertical_edges.fillet(fillet_radius)
        return shelled
    def add_countersunk_holes(self, solid):
        vertical = (
            solid.faces(">Y")
            .workplane()
            .rarray(hole_spacing, hole_spacing, hole_columns, hole_rows)
            .cskHole(hole_diameter, countersink_head_diameter, countersink_angle, depth=wall_thickness*2)
        )
        horizontal = (
            solid.faces(">X")
            .workplane()
            .rarray(hole_spacing, hole_spacing, hole_columns, hole_rows)
            .cskHole(hole_diameter, countersink_head_diameter, countersink_angle, depth=wall_thickness*2)
        )
        return vertical.union(horizontal)
    def build(self):
        base = self.base_profile()
        shaped = self.fillet_and_shell(base)
        return self.add_countersunk_holes(shaped)

result = LChannel().build()
