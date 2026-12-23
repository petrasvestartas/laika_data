import cadquery as cq

plate_length = 80.0
plate_width = 40.0
plate_thickness = 8.0
side_extension = 20.0
side_thickness = 6.0
rib_width = 4.0
rib_height = 6.0
rib_depth = 3.0
rib_spacing = 12.0
pivot_hole_diameter = 10.0
pivot_hole_offset = 20.0
fillet_radius = 2.0

base = cq.Workplane("XY").rect(plate_length, plate_width).extrude(plate_thickness)

side_wall = (
    cq.Workplane("XY")
    .rect(plate_length, side_thickness)
    .extrude(side_extension)
    .translate((0, 0, plate_thickness))
)

bracket = base.union(side_wall)

rib_count = int((plate_length - rib_spacing) / (rib_width + rib_spacing))
start_x = -plate_length/2 + rib_spacing + rib_width/2
for i in range(rib_count):
    x = start_x + i * (rib_width + rib_spacing)
    rib = (
        cq.Workplane("XY")
        .box(rib_width, rib_depth, rib_height)
        .translate(
            (
                x,
                -side_thickness/2 - rib_depth/2 + 0.5,
                plate_thickness + side_extension + rib_height/2,
            )
        )
    )
    bracket = bracket.union(rib)

bracket = (
    bracket.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(-plate_length/2 + pivot_hole_offset, side_extension/2)
    .hole(pivot_hole_diameter)
)

result = bracket.edges("Z and <Y").first().fillet(fillet_radius)
