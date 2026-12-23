import cadquery as cq

tray_length = 80.0
tray_width = 50.0
base_thickness = 5.0
wall_thickness = 0.8
lip_height = 2.0
rib_width = 6.0
rib_spacing = 20.0
hole_diameter = 4.0
hole_offset = 10.0
chamfer_dist = 0.5

class BatteryTray:
    def __init__(self, length, width, base_thk, wall_thk, lip_h, rib_w, rib_sp, hole_dia, hole_off, chamfer):
        self.length = length
        self.width = width
        self.base_thk = base_thk
        self.wall_thk = wall_thk
        self.lip_h = lip_h
        self.rib_w = rib_w
        self.rib_sp = rib_sp
        self.hole_dia = hole_dia
        self.hole_off = hole_off
        self.chamfer = chamfer
    def build(self):
        base = (
            cq.Workplane("XY")
            .rect(self.length, self.width)
            .extrude(self.base_thk)
        )
        rib_positions = []
        x = -self.length/2 + self.rib_sp
        while x < self.length/2 - self.rib_sp:
            rib_positions.append(x)
            x += self.rib_sp
        ribs = (
            cq.Workplane("XY")
            .pushPoints([(xp, 0) for xp in rib_positions])
            .rect(self.rib_w, self.width - 2*self.wall_thk)
            .extrude(self.base_thk - self.wall_thk)
        )
        solid = base.union(ribs)
        hole_pts = [
            (-self.length/2 + self.hole_off,  self.width/2 - self.hole_off),
            ( self.length/2 - self.hole_off,  self.width/2 - self.hole_off),
            (-self.length/2 + self.hole_off, -self.width/2 + self.hole_off),
            ( self.length/2 - self.hole_off, -self.width/2 + self.hole_off),
        ]
        solid = solid.faces(">Z").workplane().pushPoints(hole_pts).hole(self.hole_dia)
        shelled = solid.shell(self.wall_thk)
        lip = (
            cq.Workplane("XY")
            .rect(self.length, self.width)
            .extrude(self.lip_h)
            .translate((0,0,self.base_thk))
        )
        result = shelled.union(lip)
        result = result.edges().chamfer(self.chamfer)
        return result

tray = BatteryTray(tray_length, tray_width, base_thickness, wall_thickness, lip_height, rib_width, rib_spacing, hole_diameter, hole_offset, chamfer_dist)
result = tray.build()
