import cadquery as cq

body_diameter = 80.0
body_length = 100.0
wall_thickness = 5.0
flange_thickness = 8.0
flange_diameter = 100.0
inlet_diameter = 20.0
outlet_diameter = 25.0
inlet_offset = 10.0
outlet_offset = 10.0
mount_hole_dia = 8.0
mount_hole_spacing = 60.0
groove_radius = 2.0
groove_pitch = 10.0
groove_start_fillet = 1.0
clearance = 0.2

outer_radius = body_diameter / 2.0
inner_radius = outer_radius - wall_thickness
profile = (
    cq.Workplane('XZ')
    .moveTo(0, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, body_length - flange_thickness)
    .lineTo(inner_radius, body_length - flange_thickness)
    .lineTo(inner_radius, flange_thickness)
    .lineTo(0, flange_thickness)
    .close()
)
solid = profile.revolve()

inlet = (
    cq.Workplane('XY')
    .center(0, inlet_offset)
    .circle(inlet_diameter / 2.0)
    .extrude(body_length + 10)
)
solid = solid.cut(inlet)

outlet = (
    cq.Workplane('XY')
    .center(0, body_length - outlet_offset)
    .circle(outlet_diameter / 2.0)
    .extrude(body_length + 10)
)
solid = solid.cut(outlet)

flange = (
    cq.Workplane('XY')
    .circle(flange_diameter / 2.0)
    .extrude(flange_thickness)
)
solid = solid.union(flange)

hole_positions = [
    (-mount_hole_spacing / 2.0, flange_thickness / 2.0),
    (mount_hole_spacing / 2.0, flange_thickness / 2.0)
]
for x, y in hole_positions:
    hole = (
        cq.Workplane('XY')
        .center(x, y)
        .circle(mount_hole_dia / 2.0)
        .extrude(flange_thickness + 2)
    )
    solid = solid.cut(hole)

helix_height = body_length - 2 * flange_thickness
helix = cq.Wire.makeHelix(pitch=groove_pitch, height=helix_height, radius=inner_radius - clearance - groove_radius)

groove_profile = cq.Workplane('XY').circle(groove_radius)

groove = groove_profile.sweep(helix, multisection=False)
solid = solid.cut(groove)

result = solid.edges().first().fillet(groove_start_fillet)
