import cadquery as cq

base_outer_radius = 30.0
rib_extra_radius = 5.0
base_thickness = 10.0
rib_height = 6.0
central_hole_diameter = 6.0
mounting_hole_diameter = 4.0
num_mounting_holes = 6
rim_fillet_radius = 1.0
chamfer_distance = 0.5
slot_length = 12.0
slot_width = 3.0
slot_depth = 4.0

base = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(0, base_thickness - rib_height)
    .lineTo(base_outer_radius, base_thickness - rib_height)
    .lineTo(base_outer_radius + rib_extra_radius, base_thickness)
    .lineTo(base_outer_radius, base_thickness)
    .lineTo(base_outer_radius, 0)
    .close()
    .revolve()
)

result = base

result = result.faces(">Z").hole(central_hole_diameter)

result = (
    result.faces(">Z").workplane()
    .polarArray(radius=base_outer_radius + rib_extra_radius/2, startAngle=0, angle=360, count=num_mounting_holes)
    .hole(mounting_hole_diameter)
)

result = result.faces("<Z").edges().chamfer(chamfer_distance)

result = result.faces(">Z").edges().fillet(rim_fillet_radius)

result = (
    result.faces(">Y").first().workplane()
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth)
)
