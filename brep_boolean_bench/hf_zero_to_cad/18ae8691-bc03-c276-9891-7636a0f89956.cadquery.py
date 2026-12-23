import cadquery as cq

length = 80.0
width = 30.0
thickness = 8.0
top_radius = 5.0
tab_length = 20.0
tab_height = 10.0
tab_offset = 15.0
pocket_length = 40.0
pocket_width = 15.0
pocket_depth = 4.0
hole_diameter = 4.0
hole_depth = 6.0
hole_spacing_x = 30.0
hole_spacing_y = 10.0
chamfer_dist = 2.0
rib_thickness = 2.0
rib_height = 6.0
rib_offset = 10.0

# base bracket with rounded top
base = (
    cq.Workplane("XY")
    .lineTo(length, 0)
    .lineTo(length, width - top_radius)
    .threePointArc((length/2, width + top_radius), (0, width - top_radius))
    .close()
    .extrude(thickness)
)

# side tab attached to the right side
tab = (
    cq.Workplane("XY")
    .center(length/2 - tab_offset, 0)
    .rect(tab_length, tab_height)
    .extrude(thickness)
)

result = base.union(tab)

# recessed pocket on top surface
result = (
    result.faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(pocket_length, pocket_width)
    .cutBlind(pocket_depth)
)

# four blind holes inside the pocket
dx = hole_spacing_x / 2
dy = hole_spacing_y / 2
hole_positions = [(-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)]
for x, y in hole_positions:
    result = (
        result.faces(">Z")
        .workplane()
        .center(x, y)
        .hole(hole_diameter, depth=hole_depth)
    )

# top face bevel (chamfer)
result = result.faces(">Z").edges().chamfer(chamfer_dist)

# internal ribs for stiffness on front face
rib = (
    cq.Workplane("XZ")
    .center(0, thickness/2)
    .rect(rib_thickness, rib_height)
    .extrude(rib_offset)
)
result = result.union(rib)

# another rib mirrored
rib2 = rib.mirror(mirrorPlane="YZ")
result = result.union(rib2)
