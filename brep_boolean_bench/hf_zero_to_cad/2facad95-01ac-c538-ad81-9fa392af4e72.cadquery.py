import cadquery as cq

bracket_length = 80.0
bracket_width = 30.0
bracket_thickness = 6.0
wall_thickness = 2.0
mount_hole_dia = 6.0
mount_hole_spacing = 50.0
rib_height = 8.0
rib_thickness = 3.0
sweep_profile_width = 4.0
sweep_profile_height = 2.0
sweep_arc_radius = 8.0
fillet_radius = 0.8
chamfer_distance = 0.5

outer = (
    cq.Workplane('XY')
    .rect(bracket_width, bracket_length)
    .extrude(bracket_thickness)
)
inner = (
    cq.Workplane('XY')
    .rect(bracket_width - 2 * wall_thickness, bracket_length - 2 * wall_thickness)
    .extrude(bracket_thickness)
)
base = outer.cut(inner)
base = base.edges().chamfer(chamfer_distance)

hole_y = -bracket_length / 2 + wall_thickness + mount_hole_dia / 2
hole_positions = [(-mount_hole_spacing / 2, hole_y), (mount_hole_spacing / 2, hole_y)]
for x, y in hole_positions:
    base = (
        base
        .faces("<Z")
        .workplane()
        .center(x, y)
        .hole(mount_hole_dia)
    )

tri_pts = [(0, 0), (rib_thickness, 0), (rib_thickness / 2, rib_thickness * 0.866)]
rib = (
    cq.Workplane('XY')
    .polyline(tri_pts)
    .close()
    .extrude(rib_height)
    .translate((bracket_width / 2 - wall_thickness, 0, bracket_thickness / 2))
)
base = base.union(rib)

mid = sweep_arc_radius * 0.70710678
arc_path = (
    cq.Workplane('XY')
    .moveTo(sweep_arc_radius, 0)
    .threePointArc((mid, mid), (0, sweep_arc_radius))
    .wire()
)

pocket = (
    cq.Workplane('XY')
    .rect(sweep_profile_width, sweep_profile_height)
    .sweep(arc_path)
    .translate((-bracket_width / 2 + wall_thickness, -bracket_length / 2 + wall_thickness, bracket_thickness / 2))
)
base = base.cut(pocket)

result = base.faces('>Z').edges().fillet(fillet_radius)
