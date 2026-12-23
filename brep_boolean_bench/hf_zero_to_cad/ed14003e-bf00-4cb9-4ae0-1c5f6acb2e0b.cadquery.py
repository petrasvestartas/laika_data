import cadquery as cq
from types import SimpleNamespace as Measures

params = Measures(
    spacer_width = 60.0,
    spacer_depth = 30.0,
    spacer_height = 80.0,
    shell_thickness = 4.0,
    pilot_hole_diameter = 4.0,
    mounting_hole_diameter = 3.0,
    mounting_hole_pitch = 20.0,
    bottom_chamfer = 2.0,
    top_rib_width = 6.0,
    top_rib_height = 8.0,
    top_rib_spacing = 15.0,
    top_rib_count = 3,
    edge_fillet = 1.0,
)

class ZSpacer:
    def __init__(self, p):
        self.p = p
    def build(self):
        p = self.p
        # Base block with shell
        base = (
            cq.Workplane("XY")
            .rect(p.spacer_width, p.spacer_depth)
            .extrude(p.spacer_height)
            .edges("|Z")
            .chamfer(p.bottom_chamfer)
            .shell(-p.shell_thickness)
        )
        # Pilot hole through bottom
        base = (
            base
            .faces("<Z")
            .workplane()
            .hole(p.pilot_hole_diameter)
        )
        # Side mounting holes on outer +X face
        num_rows = int(p.spacer_height // p.mounting_hole_pitch)
        vertical_positions = [ -p.spacer_height/2 + p.mounting_hole_pitch/2 + i * p.mounting_hole_pitch for i in range(num_rows) ]
        hole_points = [(0, y) for y in vertical_positions]
        base = (
            base
            .faces(">X")
            .workplane(centerOption="CenterOfMass")
            .pushPoints(hole_points)
            .hole(p.mounting_hole_diameter)
        )
        # Top surface ribs for stiffness
        rib_spacing = p.top_rib_spacing
        rib_total_width = p.top_rib_width * p.top_rib_count + rib_spacing * (p.top_rib_count - 1)
        start_x = -rib_total_width/2 + p.top_rib_width/2
        rib_positions = [ (start_x + i * (p.top_rib_width + rib_spacing), 0) for i in range(p.top_rib_count) ]
        ribs = (
            base
            .faces(">Z")
            .workplane(centerOption="CenterOfMass")
            .pushPoints(rib_positions)
            .rect(p.top_rib_width, p.spacer_depth - 2 * p.shell_thickness)
            .extrude(p.top_rib_height)
        )
        result = ribs.union(base).edges(">Z").fillet(p.edge_fillet)
        return result

result = ZSpacer(params).build()
