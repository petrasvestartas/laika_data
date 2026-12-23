import cadquery as cq
from types import SimpleNamespace as Measures

overall_width = 80.0
overall_height = 60.0
panel_thickness = 4.0
chamfer_size = 1.0
socket_width = 30.0
socket_height = 20.0
socket_depth = 6.0
pad_width = 20.0
pad_height = 15.0
pad_depth = 2.0
mount_hole_diameter = 3.0
mount_hole_offset = 5.0
rib_thickness = 2.0
rib_width = overall_width - 10.0
rib_height = 4.0

class LaserCutPanel:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.m = measures
        self.build()
    def build(self):
        m = self.m
        base = (
            cq.Workplane("XY")
            .center(-0.5 * m.overall_width, -0.5 * m.overall_height)
            .rect(m.overall_width, m.overall_height)
            .extrude(m.panel_thickness)
            .edges("<Z")
            .chamfer(m.chamfer_size)
        )
        # add side rib for stiffness
        rib = (
            cq.Workplane("XY")
            .center(0, -0.5 * m.overall_height + m.rib_height/2)
            .rect(m.rib_width, m.rib_height)
            .extrude(m.panel_thickness)
        )
        base = base.union(rib)
        # XMount socket cutout (recess)
        socket = (
            cq.Workplane("XY")
            .center(0, 0)
            .rect(m.socket_width, m.socket_height)
            .extrude(-m.socket_depth)
            .edges("|Z and <Y")
            .fillet(0.5 * m.socket_height)
        )
        base = base.cut(socket)
        # recessed mounting pad (pocket)
        pad = (
            cq.Workplane("XY")
            .center(-0.2 * m.overall_width, 0.2 * m.overall_height)
            .rect(m.pad_width, m.pad_height)
            .extrude(-m.pad_depth)
        )
        base = base.cut(pad)
        # mounting holes on top face
        hole_positions = [
            (m.mount_hole_offset, m.mount_hole_offset),
            (m.overall_width - m.mount_hole_offset, m.mount_hole_offset),
            (m.mount_hole_offset, m.overall_height - m.mount_hole_offset),
            (m.overall_width - m.mount_hole_offset, m.overall_height - m.mount_hole_offset)
        ]
        base = (
            base.faces(">Z").workplane()
            .pushPoints(hole_positions)
            .hole(m.mount_hole_diameter)
        )
        self.result = base

measures = Measures(
    overall_width=overall_width,
    overall_height=overall_height,
    panel_thickness=panel_thickness,
    chamfer_size=chamfer_size,
    socket_width=socket_width,
    socket_height=socket_height,
    socket_depth=socket_depth,
    pad_width=pad_width,
    pad_height=pad_height,
    pad_depth=pad_depth,
    mount_hole_diameter=mount_hole_diameter,
    mount_hole_offset=mount_hole_offset,
    rib_width=rib_width,
    rib_height=rib_height
)

panel = LaserCutPanel(cq.Workplane("XY"), measures)
result = panel.result