import cadquery as cq

plate_length = 80.0
plate_width = 80.0
plate_thickness = 10.0
fin_height = 30.0
fin_thickness = 4.0
fin_spacing = 12.0
channel_radius = 5.0
shell_thickness = 0.5
chamfer_distance = 0.5
mount_hole_dia = 4.0
mount_hole_offset = 15.0

class HeatSink:
    def __init__(self):
        self.length = plate_length
        self.width = plate_width
        self.thickness = plate_thickness
        self.fin_h = fin_height
        self.fin_t = fin_thickness
        self.fin_s = fin_spacing
        self.channel_r = channel_radius
        self.shell_t = shell_thickness
        self.chamfer = chamfer_distance
        self.mount_d = mount_hole_dia
        self.mount_off = mount_hole_offset
    def base_plate(self):
        return (
            cq.Workplane("XY")
            .box(self.length, self.width, self.thickness, centered=(True, True, False))
        )
    def fin_positions(self):
        positions = []
        half = self.width / 2
        x = -half + self.fin_t / 2 + self.fin_s
        while x < half - self.fin_t / 2 - self.fin_s:
            if abs(x) > self.channel_r + self.fin_t:
                positions.append((x, 0))
            x += self.fin_t + self.fin_s
        return positions
    def add_fins(self, solid):
        return (
            solid
            .faces("+Z")
            .workplane()
            .pushPoints(self.fin_positions())
            .rect(self.fin_t, self.width)
            .extrude(self.fin_h)
        )
    def cut_central_channel(self, solid):
        channel = (
            cq.Workplane("XY")
            .circle(self.channel_r)
            .extrude(self.thickness + self.fin_h + 2)
        )
        return solid.cut(channel)
    def apply_shell_and_chamfer(self, solid):
        return (
            solid
            .shell(self.shell_t)
            .edges("|Z")
            .chamfer(self.chamfer)
        )
    def add_mounting_holes(self, solid):
        positions = [(-self.length/2 + self.mount_off, self.thickness/2),
                     (self.length/2 - self.mount_off, self.thickness/2)]
        holes = (
            cq.Workplane('XZ')
            .pushPoints(positions)
            .circle(self.mount_d/2)
            .extrude(self.width + 2)
        )
        return solid.cut(holes)
    def build(self):
        solid = self.base_plate()
        solid = self.add_fins(solid)
        solid = self.cut_central_channel(solid)
        solid = self.apply_shell_and_chamfer(solid)
        solid = self.add_mounting_holes(solid)
        return solid

result = HeatSink().build()
