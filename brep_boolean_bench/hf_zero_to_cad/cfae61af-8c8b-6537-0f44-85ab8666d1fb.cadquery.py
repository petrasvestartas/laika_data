import cadquery as cq

outer_radius = 40
inner_radius = 22
wall_thickness = outer_radius - inner_radius
bracket_height = 60
leg_thickness = 10
base_thickness = 6
pocket_radius = 12
pocket_depth = 20
pocket_chamfer = 1
hole_clearance_diameter = 5.5
hole_position_radius = outer_radius - wall_thickness/2
rib_thickness = 4
rib_height = 12
rib_count = 6
rib_angle_step = 360 / rib_count

profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, bracket_height - leg_thickness)
    .lineTo(inner_radius, bracket_height - leg_thickness)
    .lineTo(inner_radius, bracket_height)
    .lineTo(0, bracket_height)
    .close()
    .revolve()
)

flange = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(outer_radius + 5)
    .extrude(base_thickness)
)

bracket = profile.union(flange)

pocket = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(pocket_radius)
    .extrude(pocket_depth)
    .edges()
    .chamfer(pocket_chamfer)
    .translate((0, 0, bracket_height - leg_thickness - pocket_depth / 2))
)

bracket = bracket.cut(pocket)

hole = (
    cq.Workplane("XY")
    .circle(hole_clearance_diameter / 2)
    .extrude(bracket_height + 2)
    .translate((hole_position_radius, 0, -1))
)

holes = hole
for i in range(1, 4):
    rotated = hole.rotate((0, 0, 0), (0, 0, 1), i * 90)
    holes = holes.union(rotated)

bracket = bracket.cut(holes)

rib = (
    cq.Workplane("XY")
    .rect(rib_thickness, rib_height)
    .extrude(base_thickness)
    .translate((inner_radius + wall_thickness / 2, 0, 0))
)

ribs = rib
for i in range(1, rib_count):
    ribs = ribs.union(rib.rotate((0, 0, 0), (0, 0, 1), i * rib_angle_step))

bracket = bracket.union(ribs)

result = bracket