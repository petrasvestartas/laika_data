import cadquery as cq

body_length = 80
body_width = 40
body_height = 30
wall_thickness = 4
t_stem_width = 12
t_stem_height = body_height - 2 * wall_thickness
t_cross_width = 30
t_cross_thickness = 8
side_port_diameter = 6
side_port_offset = 10
fillet_radius = 1.0
mount_hole_diameter = 5
mount_spacing = 30
rib_slot_height = wall_thickness
rib_slot_thickness = 2
rib_slot_length = body_length - 2 * wall_thickness

result = (cq.Workplane('XY')
          .rect(body_width, body_length)
          .extrude(body_height))

stem = (cq.Workplane('XY')
        .rect(t_stem_width, t_stem_height)
        .extrude(body_height - 2 * wall_thickness))
cross = (cq.Workplane('XY')
         .center(0, t_stem_height/2 - t_cross_thickness/2)
         .rect(t_cross_width, t_cross_thickness)
         .extrude(body_height - 2 * wall_thickness))
channel = stem.union(cross)
result = result.cut(channel)

result = (result.faces('>X')
          .workplane()
          .center(0, side_port_offset)
          .hole(side_port_diameter))
result = (result.faces('<X')
          .workplane()
          .center(0, -side_port_offset)
          .hole(side_port_diameter))

result = (result.faces('>Z')
          .workplane()
          .pushPoints([(-mount_spacing/2, 0), (mount_spacing/2, 0)])
          .hole(mount_hole_diameter))

outer_edges = result.edges().filter(
    lambda e: abs(e.Center().x - body_width/2) < 1e-3 or abs(e.Center().x + body_width/2) < 1e-3 or
             abs(e.Center().y - body_length/2) < 1e-3 or abs(e.Center().y + body_length/2) < 1e-3
)
result = outer_edges.fillet(fillet_radius)

result = (result.faces('>Z')
          .workplane()
          .center(0, 0)
          .rect(rib_slot_thickness, rib_slot_length)
          .cutBlind(-rib_slot_height))
result = (result.faces('>Z')
          .workplane()
          .center(0, 0)
          .rect(rib_slot_length, rib_slot_thickness)
          .cutBlind(-rib_slot_height))
