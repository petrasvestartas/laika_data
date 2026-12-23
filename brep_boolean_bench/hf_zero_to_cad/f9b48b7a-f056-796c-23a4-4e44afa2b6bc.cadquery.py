import cadquery as cq

profile_radius = 10.0
sweep_radius = 20.0
counterbore_diameter = 8.0
counterbore_depth = 5.0
through_hole_diameter = 4.0
fillet_radius = 0.5
chamfer_distance = 0.8
rib_thickness = 2.0
rib_height = 8.0
num_mount_holes = 4
mount_hole_diameter = 3.0
mount_hole_radius = sweep_radius - profile_radius - 5.0
plate_width = 30.0
plate_height = 10.0
plate_thickness = 3.0

# Sweep profile
profile = (
    cq.Workplane("XY")
    .moveTo(sweep_radius, 0)
    .circle(profile_radius)
    .wire()
)

sweep_path = (
    cq.Workplane("XY")
    .moveTo(sweep_radius, 0)
    .threePointArc((sweep_radius, sweep_radius), (0, sweep_radius))
    .wire()
)

swept = profile.sweep(sweep_path, multisection=False)

# Small rectangular extension for fillet creation
start_extension = (
    cq.Workplane("XY")
    .center(sweep_radius - profile_radius/2, 0)
    .box(profile_radius, profile_radius, fillet_radius)
)

# Fillet the linear edge of the extension before union
start_extension = start_extension.edges("%Line").first().fillet(fillet_radius)

swept = swept.union(start_extension)

through_hole = (
    cq.Workplane("XY")
    .center(0, sweep_radius)
    .circle(through_hole_diameter / 2)
    .extrude(200)
)

counterbore = (
    cq.Workplane("XY")
    .center(0, sweep_radius)
    .circle(counterbore_diameter / 2)
    .extrude(counterbore_depth)
)

swept = swept.cut(through_hole).cut(counterbore)

rib = (
    cq.Workplane("XY")
    .moveTo(sweep_radius - profile_radius - rib_thickness/2, 0)
    .rect(rib_thickness, rib_height)
    .extrude(rib_thickness)
)

swept = swept.union(rib)

plate = (
    cq.Workplane("XY")
    .moveTo(sweep_radius, -plate_height/2)
    .rect(plate_width, plate_height)
    .extrude(plate_thickness)
)

# Chamfer a representative outer edge of the plate for safety
plate = plate.edges("%Line").first().chamfer(chamfer_distance)

plate = (
    plate.faces(">Z").workplane()
    .polarArray(mount_hole_radius, 0, 360, num_mount_holes)
    .hole(mount_hole_diameter)
)

result = swept.union(plate)
