import cadquery as cq
import copy
from types import SimpleNamespace as Measures

# Parameter definitions
outer_radius = 30.0
inner_radius = 20.0
total_height = 60.0
wall_thickness = outer_radius - inner_radius
rib_thickness = 2.0
rib_height = 5.0
rib_height_position = 30.0
chamfer_size = 1.0
mounting_hole_dia = 4.0
mounting_hole_offset = 12.0

class XMountSocket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = copy.deepcopy(measures)
        self.build()

    def build(self):
        m = self.measures
        outer = (
            cq.Workplane("XY")
            .circle(m.outer_radius)
            .extrude(m.total_height)
        )
        socket = (
            cq.Workplane("XY")
            .circle(m.inner_radius)
            .extrude(m.total_height)
        )
        rib = (
            cq.Workplane("XY")
            .circle(m.inner_radius + m.rib_thickness)
            .extrude(m.rib_height)
            .translate((0, 0, m.rib_height_position))
        )
        solid = outer.cut(socket).union(rib)
        solid = solid.faces(">Z").edges().chamfer(m.chamfer_size)
        hole_pts = [
            (-m.mounting_hole_offset, -m.mounting_hole_offset),
            ( m.mounting_hole_offset, -m.mounting_hole_offset),
            (-m.mounting_hole_offset,  m.mounting_hole_offset),
            ( m.mounting_hole_offset,  m.mounting_hole_offset),
        ]
        solid = (
            solid.faces(">Z")
            .workplane()
            .pushPoints(hole_pts)
            .hole(m.mounting_hole_dia)
        )
        self.model = solid

def_measures = Measures(
    outer_radius=outer_radius,
    inner_radius=inner_radius,
    total_height=total_height,
    wall_thickness=wall_thickness,
    rib_thickness=rib_thickness,
    rib_height=rib_height,
    rib_height_position=rib_height_position,
    chamfer_size=chamfer_size,
    mounting_hole_dia=mounting_hole_dia,
    mounting_hole_offset=mounting_hole_offset,
)

result = XMountSocket(cq.Workplane("XY"), def_measures).model