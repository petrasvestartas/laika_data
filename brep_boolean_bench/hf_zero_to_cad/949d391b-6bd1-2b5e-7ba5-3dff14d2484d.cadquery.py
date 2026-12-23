import cadquery as cq
from math import pi

class Measures:
    def __init__(self, **entries):
        self.__dict__.update(entries)

m = Measures(
    inlet_radius = 10.0,
    inlet_length = 20.0,
    inner_diameter = 12.0,
    sleeve_outer_radius = 18.0,
    sleeve_length = 40.0,
    chamfer_distance = 1.0,
    port_diameter = 8.0,
    port_depth = 12.0,
    port_offset = 20.0,
    hex_factor = 1.5,
    arc_offset = 5.0
)

hex_diameter = m.port_diameter * m.hex_factor

profile = (
    cq.Workplane('XZ')
    .moveTo(0, 0)
    .lineTo(m.inlet_radius, 0)
    .lineTo(m.inlet_radius, m.inlet_length)
    .threePointArc(((m.inlet_radius + m.sleeve_outer_radius) / 2 + m.arc_offset, (m.inlet_length + m.sleeve_length) / 2), (m.sleeve_outer_radius, m.sleeve_length))
    .lineTo(0, m.sleeve_length)
    .close()
)

base = profile.revolve()

base = base.faces('>Z').workplane().hole(m.inner_diameter)

base = base.faces('>Z').edges().chamfer(m.chamfer_distance)

port_cylinder = (
    cq.Workplane('XZ')
    .center(m.port_offset, m.sleeve_length/2)
    .circle(m.port_diameter/2)
    .extrude(m.sleeve_length)
)

base = base.cut(port_cylinder)

hex_cut = (
    cq.Workplane('XZ')
    .center(m.port_offset, m.sleeve_length/2)
    .polygon(6, hex_diameter)
    .extrude(m.port_depth)
)

result = base.cut(hex_cut)
