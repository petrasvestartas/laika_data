import cadquery as cq

# Parameters
outer_width = 80.0
outer_height = 60.0
plate_thickness = 5.0
corner_radius = 8.0
chamfer_distance = 1.0
hinge_hole_diameter = 6.0
hinge_offset_from_edge = 10.0
radial_hole_diameter = 5.0
radial_hole_count = 12
radial_hole_radius = 20.0
rib_width = 10.0
rib_height = 40.0
rib_thickness = 3.0
rib_spacing = 20.0

# Base plate with rectangular footprint
base = (
    cq.Workplane("XY")
    .rect(outer_width, outer_height)
    .extrude(plate_thickness)
)
# Apply chamfer to outer edges for a rounded perimeter
base = base.edges(">Z").chamfer(chamfer_distance)

# Hinge pin hole located near left edge, centered vertically
base = (
    base
    .faces(">Z")
    .workplane()
    .center(-outer_width/2 + hinge_offset_from_edge, 0)
    .hole(hinge_hole_diameter)
)

# Radial pattern of perforated circles around central axis
base = (
    base
    .faces(">Z")
    .workplane()
    .polarArray(radial_hole_radius, 0, 360 / radial_hole_count, radial_hole_count)
    .hole(radial_hole_diameter)
)

# Reinforcing ribs attached to back face (negative Z direction)
rib_positions = [(-rib_spacing/2, 0), (rib_spacing/2, 0)]
for (rx, ry) in rib_positions:
    rib = (
        cq.Workplane("XY")
        .rect(rib_width, rib_height)
        .extrude(rib_thickness)
        .translate((rx, ry, -plate_thickness/2 + rib_thickness/2))
    )
    base = base.union(rib)

result = base