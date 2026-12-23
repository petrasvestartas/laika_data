import cadquery as cq
from types import SimpleNamespace as Measures

m = Measures(
    base_width=60.0,
    base_height=30.0,
    base_thickness=6.0,
    knuckle_radius=6.0,
    knuckle_length=30.0,
    pivot_hole_diameter=4.0,
    mounting_hole_diameter=3.0,
    chamfer=0.8,
    rib_height=2.0,
    rib_width=8.0,
)

base = (
    cq.Workplane("XY")
    .rect(m.base_width, m.base_height)
    .extrude(m.base_thickness)
)

hole_offset_x = (m.base_width / 2) - 5.0
hole_offset_y = (m.base_height / 2) - 5.0
base = (
    base
    .faces("<Z")
    .workplane()
    .pushPoints([(-hole_offset_x, -hole_offset_y), (hole_offset_x, -hole_offset_y),
                 (-hole_offset_x, hole_offset_y), (hole_offset_x, hole_offset_y)])
    .hole(m.mounting_hole_diameter)
)

rib = (
    cq.Workplane("XY")
    .rect(m.base_width - 10, m.rib_width)
    .extrude(m.rib_height)
    .translate((0, 0, -m.rib_height))
)
base = base.union(rib)

bridge = (
    cq.Workplane("XY")
    .box(12.0, m.base_height, m.base_thickness)
    .translate((m.base_width/2 - 1.0, 0, m.base_thickness/2))
)
base = base.union(bridge)

# Knuckle solid cylinder correctly positioned
knuckle = (
    cq.Workplane("YZ")
    .center(m.knuckle_radius, 0)  # Y offset, Z at 0
    .circle(m.knuckle_radius)
    .extrude(m.knuckle_length)
    .translate((m.base_width/2 + m.knuckle_radius - 2.0, 0, m.base_thickness/2))
)

assembly = base.union(knuckle)

# Drill pivot hole through knuckle (coincident with cylinder axis)
assembly = (
    assembly
    .faces(">X")
    .workplane(centerOption="CenterOfMass")
    .hole(m.pivot_hole_diameter)
)

result = assembly.edges("|Z").chamfer(m.chamfer)
