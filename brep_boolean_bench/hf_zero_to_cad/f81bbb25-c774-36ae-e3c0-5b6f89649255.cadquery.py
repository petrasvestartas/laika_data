import cadquery as cq

cover_radius = 40.0
cover_thickness = 10.0
wall_thickness = 2.0
led_ring_outer_radius = 25.0
led_ring_inner_radius = 20.0
led_recess_depth = 4.0
mount_hole_diameter = 5.0
fillet_radius = 1.0
chamfer_depth = 0.5
rib_width = 4.0
rib_height = 3.0
rib_spacing = 10.0

tol = 1e-3

profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(led_ring_inner_radius, 0)
    .lineTo(led_ring_inner_radius, cover_thickness - led_recess_depth)
    .lineTo(led_ring_outer_radius, cover_thickness - led_recess_depth)
    .lineTo(led_ring_outer_radius, cover_thickness)
    .lineTo(cover_radius - wall_thickness, cover_thickness)
    .lineTo(cover_radius, cover_thickness)
    .lineTo(cover_radius, 0)
    .close()
)
base_cover = profile.revolve()

led_outer = (
    cq.Workplane("XY")
    .circle(led_ring_outer_radius)
    .extrude(led_recess_depth)
    .translate((0, 0, cover_thickness - led_recess_depth))
)
led_inner = (
    cq.Workplane("XY")
    .circle(led_ring_inner_radius)
    .extrude(led_recess_depth)
    .translate((0, 0, cover_thickness - led_recess_depth))
)
led_pocket = led_outer.cut(led_inner)
base_cover = base_cover.cut(led_pocket)

recess_edges = base_cover.edges().filter(lambda e: abs(e.Center().z - (cover_thickness - led_recess_depth)) < tol)
base_cover = recess_edges.chamfer(chamfer_depth)

top_edges = base_cover.edges().filter(lambda e: abs(e.Center().z - cover_thickness) < tol)
base_cover = top_edges.fillet(fillet_radius)

base_cover = (
    base_cover
    .faces(">Z")
    .workplane()
    .polarArray(radius=cover_radius - wall_thickness/2, startAngle=0, count=4, angle=360)
    .hole(mount_hole_diameter)
)

rib_count = int((cover_radius - wall_thickness - led_ring_outer_radius) // rib_spacing)
for i in range(rib_count):
    offset = led_ring_outer_radius + wall_thickness + (i + 0.5) * rib_spacing
    rib = (
        cq.Workplane("XY")
        .box(rib_width, rib_height, cover_thickness - led_recess_depth)
        .translate((offset + rib_width/2, 0, (cover_thickness - led_recess_depth)/2))
    )
    base_cover = base_cover.union(rib)

result = base_cover