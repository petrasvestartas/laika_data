import cadquery as cq

outer_diameter = 50.0
outer_radius = outer_diameter / 2.0
plate_thickness = 5.0
hole_diameter = 5.0
hole_radius = hole_diameter / 2.0
rib_width = 4.0
rib_height = 2.0
fillet_radius = 1.0
chamfer_distance = 0.5
boss_radius = 8.0
boss_height = 2.0
tab_width = 10.0
tab_length = 12.0
tab_height = 3.0
slot_width = 4.0
slot_length = 12.0
slot_depth = plate_thickness + rib_height + tab_height + 1.0

# Base washer plate
base = (cq.Workplane("XY")
        .circle(outer_radius)
        .extrude(plate_thickness))

# Central reinforcement boss
boss = (cq.Workplane("XY")
        .circle(boss_radius)
        .extrude(boss_height))

plate = base.union(boss)

# Central tapped hole (simple clearance hole)
plate = plate.faces(">Z").workplane().hole(hole_diameter)

# Peripheral rib as raised annular ring
rib_outer = (cq.Workplane("XY")
            .circle(outer_radius)
            .extrude(rib_height))
rib_inner = (cq.Workplane("XY")
            .circle(outer_radius - rib_width)
            .extrude(rib_height))
rib = rib_outer.cut(rib_inner)
plate = plate.union(rib)

# Four mounting tabs positioned at cardinal points
for angle in [0, 90, 180, 270]:
    tab = (cq.Workplane("XY")
           .center(outer_radius - tab_length / 2.0, 0)
           .rect(tab_width, tab_length)
           .extrude(tab_height)
           .rotate((0, 0, 0), (0, 0, 1), angle))
    plate = plate.union(tab)

# Four diagonal slots for weight relief, cut through the full thickness
for angle in [45, 135, 225, 315]:
    plate = (plate
            .faces(">Z")
            .workplane()
            .center(outer_radius - (tab_length + slot_length) / 2.0, 0)
            .rect(slot_width, slot_length)
            .rotate((0, 0, 0), (0, 0, 1), angle)
            .cutBlind(-slot_depth))

# Apply chamfer to outer rim edges on top surface
plate = plate.edges(">Z").chamfer(chamfer_distance)

result = plate