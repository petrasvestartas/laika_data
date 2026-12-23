import cadquery as cq
import math
from types import SimpleNamespace as Measures

base_width = 80.0
base_height = 60.0
plate_thickness = 8.0
boss_flat_to_flat = 30.0
boss_height = 15.0
through_hole_dia = 10.0
clearance_hole_dia = 4.0
clearance_hole_count = 6
clearance_spacing = 12.0
clearance_edge_offset = 10.0
edge_chamfer = 1.0

measures = Measures(
    base_width=base_width,
    base_height=base_height,
    thickness=plate_thickness,
    boss_flat_to_flat=boss_flat_to_flat,
    boss_height=boss_height,
    through_hole_dia=through_hole_dia,
    clearance_hole_dia=clearance_hole_dia,
    clearance_hole_count=clearance_hole_count,
    clearance_spacing=clearance_spacing,
    clearance_edge_offset=clearance_edge_offset,
    edge_chamfer=edge_chamfer,
)

class WallMountBracket:
    def __init__(self, workplane, measures):
        self.wp = workplane
        self.m = measures
        self.build()
    def build(self):
        m = self.m
        base = (
            cq.Workplane("XY")
            .rect(m.base_width, m.base_height)
            .extrude(m.thickness)
        )
        hex_radius = m.boss_flat_to_flat / (2 * math.cos(math.radians(30)))
        boss = (
            base.faces(">Y").workplane()
            .center(0, 0)
            .polygon(6, 2 * hex_radius)
            .extrude(m.boss_height)
        )
        part = base.union(boss)
        part = part.faces("<Z").hole(m.through_hole_dia)
        part = (
            part.faces("+X")
            .center(m.clearance_edge_offset, 0)
            .rarray(0, m.clearance_spacing, 1, m.clearance_hole_count)
            .hole(m.clearance_hole_dia)
        )
        result = part.edges().chamfer(m.edge_chamfer)
        self.model = result

bracket = WallMountBracket(cq.Workplane("XY"), measures)
result = bracket.model
