import cadquery as cq

outer_diameter = 80.0
cover_thickness = 10.0
rib_count = 8
rib_width = 4.0
rib_height = 5.0
inner_margin = 10.0
vent_radius = 30.0
vent_count = 12
hexagon_side = 5.0
chamfer_distance = 1.0
central_boss_dia = 15.0
central_boss_height = 3.0

base = cq.Workplane('XY').circle(outer_diameter/2).extrude(cover_thickness)
base = base.edges().chamfer(chamfer_distance)

rib_length = outer_diameter/2 - inner_margin
rib = (
    cq.Workplane('XY')
    .rect(rib_width, rib_length)
    .extrude(rib_height)
    .translate((0, inner_margin + rib_length/2, 0))
)

ribs = rib
for i in range(1, rib_count):
    angle = 360.0 / rib_count * i
    ribs = ribs.union(rib.rotate((0,0,0), (0,0,1), angle))

# Central boss for mounting
boss = cq.Workplane('XY').circle(central_boss_dia/2).extrude(central_boss_height)

result = base.union(ribs).union(boss)

# Hexagonal vent cutout
hex = cq.Workplane('XY').polygon(6, hexagon_side).extrude(cover_thickness + rib_height)
vent = hex.translate((vent_radius, 0, 0))
vent_array = vent
for i in range(1, vent_count):
    angle = 360.0 / vent_count * i
    vent_array = vent_array.union(vent.rotate((0,0,0), (0,0,1), angle))

result = result.cut(vent_array)
