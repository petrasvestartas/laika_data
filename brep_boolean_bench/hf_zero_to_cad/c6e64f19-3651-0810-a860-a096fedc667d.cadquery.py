import cadquery as cq

# Parameters
outer_radius = 45.0
plate_thickness = 8.0
tab_width = 20.0
tab_height = 12.0
vent_base_width = 6.0
vent_radial_depth = 12.0
num_vents = 12
boss_radius = 12.0
mount_hole_dia = 5.0
mount_hole_radius = 30.0
rib_width = 4.0
rib_count = 3
chamfer_distance = 1.0

# Base plate (circle + rectangular tab) with chamfer on outer edge
base_plate = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .rect(tab_width, tab_height)
    .extrude(plate_thickness)
)
base_plate = base_plate.edges("|Z").chamfer(chamfer_distance)

# Central boss
boss = cq.Workplane("XY").circle(boss_radius).extrude(plate_thickness)

# Mounting holes on four cardinal directions
mount_pts = [
    (mount_hole_radius, 0),
    (0, mount_hole_radius),
    (-mount_hole_radius, 0),
    (0, -mount_hole_radius),
]
for pt in mount_pts:
    boss = (
        boss
        .faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .center(pt[0], pt[1])
        .hole(mount_hole_dia, depth=plate_thickness)
    )

# Radial ribs attached to boss
rib_length = outer_radius - boss_radius
ribs = cq.Workplane("XY")
for i in range(rib_count):
    angle = i * 360.0 / rib_count
    rib = (
        cq.Workplane("XY")
        .rect(rib_width, rib_length)
        .extrude(plate_thickness)
        .translate((0, boss_radius + rib_length / 2.0, 0))
        .rotate((0, 0, 0), (0, 0, 1), angle)
    )
    ribs = ribs.union(rib)

# Assemble base with boss, ribs, and base_plate
base = base_plate.union(boss).union(ribs)

# Triangular vent solid (full thickness)
vent_solid = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (-vent_radial_depth, -vent_base_width / 2.0),
        (-vent_radial_depth, vent_base_width / 2.0),
        (0, 0),
    ])
    .close()
    .extrude(plate_thickness)
    .translate((outer_radius, 0, 0))
)

# Apply vent array
for i in range(num_vents):
    angle = i * 360.0 / num_vents
    vent = vent_solid.rotate((0, 0, 0), (0, 0, 1), angle)
    base = base.cut(vent)

result = base
