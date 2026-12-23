import cadquery as cq

# Parameters
length = 100.0
outer_width = 60.0
outer_height = 40.0
wall_thickness = 5.0
inner_fillet_radius = 2.0
outer_chamfer = 1.0
mount_hole_dia = 5.0
mount_hole_spacing = 30.0
mount_hole_edge = 10.0

# Base block
result = cq.Workplane("XY").box(length, outer_width, outer_height)

# Inner channel (hollow) with filleted inner corners
inner_width = outer_width - 2 * wall_thickness
inner_height = outer_height - 2 * wall_thickness
inner_channel = (
    cq.Workplane("XY")
    .rect(inner_width, inner_height)
    .extrude(length)
    .edges("|X")
    .fillet(inner_fillet_radius)
)
result = result.cut(inner_channel)

# Outer chamfer on all edges parallel to Y or Z (perimeter)
result = result.edges("|Y or |Z").chamfer(outer_chamfer)

# Mounting holes on top face (+Z)
hole_x_positions = [ -length/2 + mount_hole_edge,  length/2 - mount_hole_edge ]
hole_y_offsets = [ -mount_hole_spacing/2, mount_hole_spacing/2 ]
points = [(x, y) for x in hole_x_positions for y in hole_y_offsets]
result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(points)
    .hole(mount_hole_dia)
)
