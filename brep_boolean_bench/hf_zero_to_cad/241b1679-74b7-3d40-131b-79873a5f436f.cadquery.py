import cadquery as cq

outer_diameter = 80
inner_diameter_top = 40
inner_diameter_bottom = 30
ring_height = 10
fillet_radius = 2
bore_diameter = 8
hole_diameter = 6
hole_count = 4
hole_center_radius = outer_diameter/2 - 5
inner_relief_diameter = 20
inner_relief_depth = 2

outer_radius = outer_diameter/2
inner_radius_top = inner_diameter_top/2
inner_radius_bottom = inner_diameter_bottom/2
bore_radius = bore_diameter/2
hole_radius = hole_diameter/2
inner_relief_radius = inner_relief_diameter/2

profile = (
    cq.Workplane("XZ")
    .moveTo(outer_radius, 0)
    .lineTo(outer_radius, ring_height)
    .lineTo(inner_radius_top, ring_height)
    .lineTo(inner_radius_bottom, 0)
    .close()
)

base = profile.revolve()
base = base.edges(">Z").fillet(fillet_radius)

central_bore = cq.Workplane("XY").circle(bore_radius).extrude(ring_height + 2)
spacer = base.cut(central_bore)

for i in range(hole_count):
    angle = i * 360 / hole_count
    hole = (
        cq.Workplane("XY")
        .circle(hole_radius)
        .extrude(ring_height + 2)
        .translate((hole_center_radius, 0, 0))
        .rotate((0, 0, 0), (0, 0, 1), angle)
    )
    spacer = spacer.cut(hole)

inner_relief = (
    cq.Workplane("XY")
    .circle(inner_relief_radius)
    .extrude(inner_relief_depth)
    .translate((inner_radius_top - inner_relief_depth, 0, 0))
)
spacer = spacer.cut(inner_relief)

result = spacer