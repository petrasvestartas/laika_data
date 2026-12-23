import cadquery as cq
import math
outer_diameter = 80.0
plate_thickness = 6.0
recess_diameter = 40.0
recess_depth = 3.0
rib_width = 4.0
rib_height = 2.0
hole_diameter = 5.0
hole_radius = 30.0
chamfer_size = 0.5
slot_width = 6.0
slot_length = 12.0
outer_radius = outer_diameter / 2.0
rib_outer_diameter = recess_diameter + 2 * rib_width
base_plate = (
    cq.Workplane("XY")
    .polygon(8, outer_diameter)
    .extrude(plate_thickness)
)
base_with_pocket = (
    base_plate
    .faces(">Z")
    .workplane()
    .polygon(8, recess_diameter)
    .cutBlind(-recess_depth)
)
rib_outer = (
    base_with_pocket
    .faces(">Z")
    .workplane()
    .polygon(8, rib_outer_diameter)
    .extrude(rib_height)
)
rib_inner = (
    base_with_pocket
    .faces(">Z")
    .workplane()
    .polygon(8, recess_diameter)
    .extrude(rib_height)
)
raised_rib = rib_outer.cut(rib_inner)
combined = base_with_pocket.union(raised_rib)
combined = (
    combined
    .faces(">Z")
    .workplane()
    .circle(hole_diameter / 2.0)
    .polarArray(hole_radius, 0, 360, 12)
    .cutBlind(-(plate_thickness + rib_height))
)
side_offset = outer_radius * math.cos(math.pi / 8.0)
combined = (
    combined
    .faces(">Z")
    .workplane()
    .polarArray(side_offset, 0, 360, 4)
    .rect(slot_width, slot_length)
    .cutBlind(-plate_thickness)
)
central_boss_height = 3.0
central_boss_dia = 10.0
combined = (
    combined
    .faces("<Z")
    .workplane()
    .circle(central_boss_dia / 2.0)
    .extrude(central_boss_height)
)
result = combined
