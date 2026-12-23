import cadquery as cq

slab_length = 100.0
slab_width = 80.0
slab_thickness = 10.0
rib_width = 20.0
rib_height = 6.0
hole_diameter = 8.0
hole_spacing_x = 25.0
hole_spacing_y = 30.0
edge_clearance = 10.0
chamfer_distance = 2.0
fillet_radius = 1.5
boss_diameter = 12.0
boss_height = 8.0

base = cq.Workplane('XY').box(slab_length, slab_width, slab_thickness)

rib = (
    cq.Workplane('XY')
    .workplane(offset=slab_thickness / 2)
    .rect(rib_width, slab_length)
    .extrude(rib_height)
)

result = base.union(rib)

hole_grid_x = int((slab_length - 2 * edge_clearance) // hole_spacing_x) + 1
hole_grid_y = int((slab_width - 2 * edge_clearance) // hole_spacing_y) + 1
hole_positions = []
for i in range(hole_grid_x):
    x = -slab_length / 2 + edge_clearance + i * hole_spacing_x
    for j in range(hole_grid_y):
        y = -slab_width / 2 + edge_clearance + j * hole_spacing_y
        hole_positions.append((x, y))

result = (
    result
    .faces('>Z')
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

result = result.edges('|Z').chamfer(chamfer_distance)

result = result.faces('>Z').edges().fillet(fillet_radius)

boss = (
    cq.Workplane('XY')
    .center(slab_length / 2 - edge_clearance - boss_diameter / 2, slab_width / 2 - edge_clearance - boss_diameter / 2)
    .circle(boss_diameter / 2)
    .extrude(boss_height)
)

result = result.union(boss)
