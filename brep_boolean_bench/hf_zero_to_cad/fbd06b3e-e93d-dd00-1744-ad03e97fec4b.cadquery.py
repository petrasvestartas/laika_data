import cadquery as cq

plate_diameter = 80.0
plate_thickness = 5.0
rib_width = 5.0
rib_height = 3.0
slot_width = 1.0
slot_length = 8.0
grid_rows = 2
grid_cols = 4
clearance = 2.0
edge_chamfer = 0.3
rib_chamfer = 0.2

base = cq.Workplane("XY").circle(plate_diameter/2).extrude(plate_thickness)

inner_radius = (plate_diameter/2) - rib_width
rib = (
    cq.Workplane("XY")
    .circle(plate_diameter/2)
    .circle(inner_radius)
    .extrude(rib_height)
    .translate((0, 0, plate_thickness))
)

result = base.union(rib)

pitch_x = slot_length + clearance
pitch_y = slot_width + clearance

slots = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(slot_width, slot_length)
    .rarray(pitch_x, pitch_y, grid_cols, grid_rows)
    .extrude(plate_thickness)
)

result = result.cut(slots)

result = result.edges("|Z").chamfer(edge_chamfer)
result = result.faces("<Z").edges().chamfer(rib_chamfer)
