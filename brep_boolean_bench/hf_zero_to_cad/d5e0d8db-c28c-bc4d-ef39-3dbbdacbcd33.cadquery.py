import cadquery as cq

# Parameters
plate_width = 80
plate_depth = 60
plate_thickness = 6
vertical_fillet_radius = 3
chamfer_size = 0.2
rib_width = 8
rib_depth = 20
rib_height = 3
rib_spacing_x = 20
rib_spacing_y = 25
rib_rows = 2
rib_columns = 3
central_slot_length = 40
central_slot_radius = 4
star_hole_radius = 3
star_radius = 22
star_points = 5

# Base plate with vertical fillet
base = (
    cq.Workplane("XY")
    .box(plate_width, plate_depth, plate_thickness)
    .edges("|Z").fillet(vertical_fillet_radius)
)
# Interior ribs on bottom face
ribs = (
    base
    .faces("<Z")
    .workplane()
    .rect(rib_width, rib_depth)
    .rarray(rib_spacing_x, rib_spacing_y, rib_columns, rib_rows)
    .extrude(rib_height)
)
result = base.union(ribs)
# Central rounded slot on top face
result = (
    result
    .faces(">Z")
    .workplane()
    .slot2D(central_slot_length, central_slot_radius, 0)
    .cutThruAll()
)
# Star pattern holes on top face
result = (
    result
    .faces(">Z")
    .workplane()
    .polarArray(star_radius, 0, star_points, star_points)
    .hole(star_hole_radius)
)
# Apply small chamfer to suitable edges
result = result.edges().chamfer(chamfer_size)
