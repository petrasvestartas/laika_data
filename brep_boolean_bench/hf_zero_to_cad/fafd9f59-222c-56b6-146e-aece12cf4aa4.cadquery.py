
import cadquery as cq

plate_length = 80.0
plate_width = 60.0
plate_thickness = 5.0
central_hole_dia = 20.0
blind_hole_dia = 8.0
blind_hole_depth = 3.0
chamfer_distance = 2.0
rib_width = 6.0
rib_height = 2.0
rib_spacing = 20.0

base = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

rib_count = int((plate_width - rib_width) / rib_spacing) + 1
combined = base
for i in range(rib_count):
    x_offset = -plate_width / 2 + rib_width / 2 + i * rib_spacing
    rib = (
        cq.Workplane("XY")
        .rect(rib_width, rib_height)
        .extrude(plate_thickness)
        .translate((x_offset, 0, 0))
    )
    combined = combined.union(rib)

combined = (
    combined
    .faces(">Z")
    .workplane()
    .hole(central_hole_dia)
)

hole_offset = plate_width / 2 - 15.0
combined = (
    combined
    .faces(">Z")
    .workplane()
    .polarArray(count=4, startAngle=0, angle=360, radius=hole_offset)
    .hole(blind_hole_dia, blind_hole_depth)
)

result = combined.edges("|Z").chamfer(chamfer_distance)
