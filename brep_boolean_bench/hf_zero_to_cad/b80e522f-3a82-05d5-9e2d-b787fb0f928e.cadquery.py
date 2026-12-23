import cadquery as cq
import copy
from types import SimpleNamespace as Measures

class AluminumBracket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = copy.deepcopy(measures)
        self.build()

    def build(self):
        m = self.measures
        # Base plate with mounting holes and chamfered corner
        base = (
            cq.Workplane('XY')
            .center(-0.5 * m.plate_width, -0.5 * m.plate_depth)
            .polyline([
                (0, 0),
                (m.plate_width, 0),
                (m.plate_width, m.plate_depth),
                (0, m.plate_depth),
                (0, 0)
            ])
            .close()
            .extrude(-m.plate_thickness)
            .edges('<X and <Y')
            .chamfer(m.corner_chamfer)
        )
        # Add through mounting holes in a grid
        base = (
            base.faces('>Z')
            .workplane()
            .rarray(m.mount_spacing_x, m.mount_spacing_y, m.mount_count_x, m.mount_count_y)
            .translate((m.mount_origin_x, m.mount_origin_y, 0))
            .hole(m.mount_hole_diameter)
        )
        # XMount socket pocket with tapered guide
        socket = (
            cq.Workplane('XY')
            .center(-0.5 * m.socket_width, -0.5 * m.socket_depth)
            .polyline([
                (0, 0),
                (m.socket_width, 0),
                (m.socket_width, m.socket_depth),
                (0, m.socket_depth),
                (0, 0)
            ])
            .close()
            .extrude(-m.socket_height)
        )
        guide = (
            cq.Workplane('XY')
            .center(-0.5 * m.socket_width, -0.5 * m.socket_depth)
            .moveTo(0, 0)
            .lineTo(m.socket_width, 0)
            .lineTo(m.socket_width/2, -m.socket_taper_depth)
            .close()
            .extrude(-m.socket_height)
        )
        socket_feature = socket.union(guide).translate((m.socket_offset_x, m.socket_offset_y, 0))
        # Threaded insert cavity (blind hole)
        insert = (
            cq.Workplane('XY')
            .circle(m.insert_diameter/2)
            .extrude(-m.insert_depth)
            .translate((m.insert_offset_x, m.insert_offset_y, 0))
        )
        # Cut socket and insert from base plate
        solid = base.cut(socket_feature).cut(insert)
        # Reinforcing rib on back side
        rib = (
            cq.Workplane('XY')
            .center(-0.5 * m.rib_width, -0.5 * (m.plate_depth - m.rib_depth))
            .rect(m.rib_width, m.rib_depth)
            .extrude(-m.rib_thickness)
            .translate((m.rib_offset_x, m.rib_offset_y, 0))
        )
        solid = solid.union(rib)
        self.model = solid

# Parameter definitions (max dimension 100 units)
measures = Measures(
    plate_width=80.0,
    plate_depth=50.0,
    plate_thickness=8.0,
    corner_chamfer=2.0,
    socket_width=30.0,
    socket_depth=20.0,
    socket_height=12.0,
    socket_taper_depth=5.0,
    socket_offset_x=-10.0,
    socket_offset_y=10.0,
    insert_diameter=6.0,
    insert_depth=20.0,
    insert_offset_x=20.0,
    insert_offset_y=-15.0,
    mount_hole_diameter=4.0,
    mount_spacing_x=30.0,
    mount_spacing_y=30.0,
    mount_count_x=2,
    mount_count_y=2,
    mount_origin_x=-15.0,
    mount_origin_y=-10.0,
    rib_width=70.0,
    rib_depth=8.0,
    rib_thickness=4.0,
    rib_offset_x=5.0,
    rib_offset_y=0.0,
)

bracket = AluminumBracket(cq.Workplane('XY'), measures)
result = bracket.model
