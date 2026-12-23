import cadquery as cq

outer_radius = 20.0
inner_radius = 15.0
rail_length = 80.0
helix_turns = 3.0
groove_width = 2.0
groove_depth = 1.0
fillet_radius = 0.5
hole_diameter = 4.0
hole_spacing = 30.0
hole_offset = 10.0

base_cylinder = cq.Workplane('XY').circle(outer_radius).extrude(rail_length)
inner_cylinder = cq.Workplane('XY').circle(inner_radius).extrude(rail_length)
tube = base_cylinder.cut(inner_cylinder)

profile = (cq.Workplane('XY')
           .rect(groove_width, groove_depth)
           .translate((outer_radius - groove_depth, 0)))

groove_solid = profile.twistExtrude(rail_length, helix_turns*360, combine=False)

tube_with_groove = tube.cut(groove_solid)

tube_fillet = tube_with_groove.faces('>Z').edges().fillet(fillet_radius)
tube_fillet = tube_fillet.faces('<Z').edges().fillet(fillet_radius)

hole = (cq.Workplane('XY')
        .circle(hole_diameter/2)
        .extrude(rail_length))

hole1 = hole.translate((0, hole_offset, hole_spacing))
hole2 = hole.translate((0, -hole_offset, rail_length - hole_spacing))

result = tube_fillet.cut(hole1).cut(hole2)
