import cadquery as cq
import math

pitch_cone_angle = 50.0
cone_half_angle = pitch_cone_angle / 2.0
gear_height = 30.0
hub_radius = 10.0
hub_height = 15.0
gear_root_radius = hub_radius + 5.0
tooth_depth = 2.0
tooth_width_angle = 10.0
num_teeth = 20
mount_plate_width = 30.0
mount_plate_height = 10.0
mount_plate_depth = 5.0
chamfer_distance = 0.5
knurl_cyl_radius = 0.8
knurl_spacing = 3.0

def outer_radius_func():
    return hub_radius + gear_height * math.tan(math.radians(cone_half_angle))

outer_radius = outer_radius_func()

cone_profile = [
    (0.0, 0.0),
    (hub_radius, 0.0),
    (gear_root_radius, hub_height),
    (outer_radius, gear_height)
]

cone_solid = (
    cq.Workplane("XZ")
    .polyline(cone_profile)
    .close()
    .revolve()
)

hub = cq.Workplane("XY").circle(hub_radius).extrude(hub_height)

gear_body = cone_solid.union(hub)

# Tooth dimensions based on radius at hub height (gear_root_radius)
tooth_width_arc = (tooth_width_angle / 360.0) * 2.0 * math.pi * gear_root_radius

def create_tooth():
    return (
        cq.Workplane("XY")
        .workplane(offset=hub_height)
        .center(gear_root_radius, 0.0)
        .rect(tooth_width_arc, tooth_depth)
        .extrude(5.0)
    )

base_tooth = create_tooth()

def add_tooth_pattern(solid, tooth, count):
    result = solid
    for i in range(count):
        angle = i * 360.0 / count
        rotated = tooth.rotate((0, 0, 0), (0, 0, 1), angle)
        result = result.union(rotated)
    return result

gear_with_teeth = add_tooth_pattern(gear_body, base_tooth, num_teeth)

# Knurl dimples on hub top face
knurl_grid = (
    cq.Workplane("XY")
    .workplane(offset=hub_height)
    .rarray(knurl_spacing, knurl_spacing,
            int(2 * hub_radius / knurl_spacing) + 1,
            int(2 * hub_radius / knurl_spacing) + 1)
    .circle(knurl_cyl_radius)
    .extrude(-0.5)
)

gear_knurled = gear_with_teeth.cut(knurl_grid)

# Recessed mounting plate pocket on negative X side
mount_pocket = (
    gear_knurled
    .faces("<X")
    .workplane()
    .rect(mount_plate_width, mount_plate_height)
    .cutBlind(mount_plate_depth)
)

result = (
    mount_pocket
    .edges("|Z")
    .chamfer(chamfer_distance)
)
