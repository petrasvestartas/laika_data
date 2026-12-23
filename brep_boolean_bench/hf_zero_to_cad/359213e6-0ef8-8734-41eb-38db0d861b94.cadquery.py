import cadquery as cq

# Parameters
panel_width = 80.0
panel_height = 60.0
panel_outer_thickness = 8.0
shell_wall_thickness = 1.5
corner_radius = 5.0
fillet_radius = 0.3
slot_width = 8.0
slot_height = 12.0
slot_spacing_x = 12.0
slot_spacing_y = 20.0
num_slots_x = 5
num_slots_y = 2

class VentilationPanel:
    def __init__(self):
        self.w = panel_width
        self.h = panel_height
        self.thick = panel_outer_thickness
        self.wall = shell_wall_thickness
        self.cr = corner_radius
        self.fillet = fillet_radius
        self.slot_w = slot_width
        self.slot_h = slot_height
        self.slot_dx = slot_spacing_x
        self.slot_dy = slot_spacing_y
        self.nx = num_slots_x
        self.ny = num_slots_y

    def _base_profile(self):
        wp = cq.Workplane('XY')
        wp = (wp.lineTo(-self.w/2 + self.cr, 0)
                .radiusArc((-self.w/2, self.cr), self.cr)
                .lineTo(-self.w/2, self.h - self.cr)
                .radiusArc((-self.w/2 + self.cr, self.h), self.cr)
                .lineTo(self.w/2 - self.cr, self.h)
                .radiusArc((self.w/2, self.h - self.cr), self.cr)
                .lineTo(self.w/2, self.cr)
                .radiusArc((self.w/2 - self.cr, 0), self.cr)
                .close())
        return wp

    def _add_slots(self, solid):
        slot = (cq.Workplane('XY')
                .rect(self.slot_w, self.slot_h)
                .extrude(self.thick + 2))
        start_x = - (self.nx - 1) * self.slot_dx / 2
        start_y = - (self.ny - 1) * self.slot_dy / 2
        for i in range(self.nx):
            for j in range(self.ny):
                x = start_x + i * self.slot_dx
                y = start_y + j * self.slot_dy
                solid = solid.cut(slot.translate((x, y, 0)))
        return solid

    def build(self):
        base = self._base_profile().extrude(self.thick)
        panel = base.shell(-self.wall)
        panel = panel.faces('>Z').edges().fillet(self.fillet)
        panel = self._add_slots(panel)
        return panel

result = VentilationPanel().build()
