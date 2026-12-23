import cadquery as cq
from types import SimpleNamespace as Measures

frame_width = 80.0
frame_height = 60.0
frame_depth = 10.0
wall_thickness = 4.0
rib_width = 3.0
rib_spacing = 12.0
rib_height = 2.0
vent_slot_width = 6.0
vent_slot_height = 20.0
vent_slot_spacing = 14.0
vent_cut_depth = 2.0
chamfer_size = 0.8
bolt_hole_diameter = 4.5
bolt_head_diameter = 8.6
bolt_head_angle = 90.0
bolt_spacing = 40.0

class SwitchWallMount:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        base = (
            cq.Workplane("XY")
            .rect(m.frame_width, m.frame_height)
            .extrude(m.frame_depth)
        )
        cavity = (
            base.faces('>Z').workplane()
            .rect(m.frame_width - 2*m.wall_thickness, m.frame_height - 2*m.wall_thickness)
            .cutBlind(-m.frame_depth)
        )
        ribs = (
            cavity.faces('>Z').workplane()
            .rarray(m.rib_spacing, 0, int((m.frame_width - 2*m.wall_thickness)//m.rib_spacing), 1)
            .rect(m.rib_width, m.frame_width - 2*m.wall_thickness)
            .extrude(m.rib_height)
        )
        with_ribs = cavity.union(ribs, clean=True)
        ventilation = (
            with_ribs.faces('>Z').workplane()
            .rarray(m.vent_slot_spacing, 0, int((m.frame_width - 2*m.wall_thickness)//m.vent_slot_spacing), 1)
            .rect(m.vent_slot_width, m.vent_slot_height)
            .cutBlind(-m.vent_cut_depth)
        )
        bolt_holes = (
            ventilation.faces('<Y').workplane()
            .pushPoints([(-m.bolt_spacing/2, 0), (m.bolt_spacing/2, 0)])
            .cboreHole(m.bolt_hole_diameter, m.bolt_head_diameter, m.bolt_head_angle)
        )
        result = bolt_holes.edges('|Z').chamfer(m.chamfer_size)
        self.model = result

measures = Measures(
    frame_width=frame_width,
    frame_height=frame_height,
    frame_depth=frame_depth,
    wall_thickness=wall_thickness,
    rib_width=rib_width,
    rib_spacing=rib_spacing,
    rib_height=rib_height,
    vent_slot_width=vent_slot_width,
    vent_slot_height=vent_slot_height,
    vent_slot_spacing=vent_slot_spacing,
    vent_cut_depth=vent_cut_depth,
    chamfer_size=chamfer_size,
    bolt_hole_diameter=bolt_hole_diameter,
    bolt_head_diameter=bolt_head_diameter,
    bolt_head_angle=bolt_head_angle,
    bolt_spacing=bolt_spacing,
)

part = SwitchWallMount(cq.Workplane('XY'), measures)
result = part.model