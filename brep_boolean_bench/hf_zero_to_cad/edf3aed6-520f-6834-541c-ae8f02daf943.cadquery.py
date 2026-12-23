import cadquery as cq

cover_diameter = 80.0
cover_height = 20.0
wall_thickness = 4.0
groove_depth = 2.0
groove_width = 3.0
fillet_radius = 1.5
mounting_hole_diameter = 4.0
mounting_hole_radius_offset = 20.0
tab_width = 6.0
tab_height = 4.0
rib_height = 0.8
rib_thickness = 0.5

outer_radius = cover_diameter / 2.0
inner_radius = outer_radius - wall_thickness

base = (cq.Workplane('XY')
        .circle(outer_radius)
        .extrude(cover_height))

inner_cyl = (cq.Workplane('XY')
            .circle(inner_radius)
            .extrude(cover_height))

shell = base.cut(inner_cyl)

groove_cyl = (cq.Workplane('XY')
              .circle(inner_radius - groove_width / 2.0)
              .extrude(groove_depth)
              .translate((0, 0, cover_height - groove_depth)))

shell = shell.cut(groove_cyl)

hole_cyl = (cq.Workplane('XY')
            .circle(mounting_hole_diameter / 2.0)
            .extrude(cover_height + 2.0))

hole_positions = [
    (mounting_hole_radius_offset, 0),
    (0, mounting_hole_radius_offset),
    (-mounting_hole_radius_offset, 0),
    (0, -mounting_hole_radius_offset)
]

holes = cq.Workplane('XY')
for pos in hole_positions:
    holes = holes.union(hole_cyl.translate((pos[0], pos[1], 0)))

shell = shell.cut(holes)

rib_outer_radius = outer_radius - 1.0
rib_inner_radius = inner_radius + 1.0
rib = (cq.Workplane('XY')
       .circle(rib_outer_radius)
       .circle(rib_inner_radius)
       .extrude(rib_height)
       .translate((0, 0, cover_height - rib_height)))

shell = shell.union(rib)

tabs = cq.Workplane('XY')
for angle in [0, 90, 180, 270]:
    tab = (cq.Workplane('XY')
           .rect(tab_width, tab_height)
           .extrude(wall_thickness)
           .translate((outer_radius, 0, cover_height / 2.0))
           .rotate((0, 0, 0), (0, 0, 1), angle))
    tabs = tabs.union(tab)

shell = shell.union(tabs)

result = shell.edges('>Z').fillet(fillet_radius)
