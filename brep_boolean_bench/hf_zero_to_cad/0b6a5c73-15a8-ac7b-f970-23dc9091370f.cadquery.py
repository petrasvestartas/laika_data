
import cadquery as cq

plate_width = 80.0
plate_height = 100.0
plate_thickness = 10.0
boss_diameter = 30.0
shoulder_diameter = 20.0
boss_height = 12.0
shoulder_step = 7.0
hole_diameter = 3.3
hole_spacing_x = 40.0
hole_spacing_y = 30.0
rib_thickness = 4.0
rib_width = 6.0
rib_height = 8.0
chamfer_size = 1.0
slot_length = 30.0
slot_width = 10.0
pocket_diameter = 20.0
pocket_depth = 5.0

# Base plate solid
base_plate = (
    cq.Workplane("XY")
    .rect(plate_width, plate_height)
    .extrude(plate_thickness)
)

# Slot cut through plate for linkage access
slot_center_x = -plate_width / 2 + slot_width / 2 + 2
slot_cut = (
    cq.Workplane("XY")
    .center(slot_center_x, 0)
    .rect(slot_length, slot_width)
    .extrude(plate_thickness + 2)
)
base_plate = base_plate.cut(slot_cut)

# Reinforcing ribs on each long edge
rib1 = (
    cq.Workplane("XY")
    .workplane(offset=plate_thickness)
    .center(-plate_width / 2 + rib_thickness / 2 + 2, 0)
    .rect(rib_thickness, plate_height - 20)
    .extrude(rib_height)
)
rib2 = (
    cq.Workplane("XY")
    .workplane(offset=plate_thickness)
    .center(plate_width / 2 - rib_thickness / 2 - 2, 0)
    .rect(rib_thickness, plate_height - 20)
    .extrude(rib_height)
)
base_plate = base_plate.union(rib1).union(rib2)

# Central boss with stepped shoulder
lower_cyl = (
    cq.Workplane("XY")
    .workplane(offset=plate_thickness)
    .circle(boss_diameter / 2)
    .extrude(shoulder_step)
)
upper_cyl = (
    cq.Workplane("XY")
    .workplane(offset=plate_thickness + shoulder_step)
    .circle(shoulder_diameter / 2)
    .extrude(boss_height - shoulder_step)
)
central_boss = lower_cyl.union(upper_cyl)
base_plate = base_plate.union(central_boss)

# Internal pocket for mass reduction beneath boss
pocket_solid = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(pocket_diameter / 2)
    .extrude(pocket_depth)
    .translate((0, 0, plate_thickness - pocket_depth))
)
base_plate = base_plate.cut(pocket_solid)

# Four M4 tapped holes around boss
hole_positions = [
    ( hole_spacing_x / 2,  hole_spacing_y / 2),
    ( hole_spacing_x / 2, -hole_spacing_y / 2),
    (-hole_spacing_x / 2,  hole_spacing_y / 2),
    (-hole_spacing_x / 2, -hole_spacing_y / 2),
]
base_plate = (
    base_plate
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter, depth=plate_thickness + boss_height + 2)
)

# Chamfer external vertical edges for safety
result = base_plate.edges("|Z").chamfer(chamfer_size)
