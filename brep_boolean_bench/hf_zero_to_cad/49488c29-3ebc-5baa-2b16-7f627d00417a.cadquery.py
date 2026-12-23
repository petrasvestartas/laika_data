import cadquery as cq

outer_diameter = 60
wall_thickness = 5
inner_diameter = outer_diameter - 2 * wall_thickness
cap_height = 20
lip_height = 3
lip_outer_diameter = outer_diameter + 10
lip_fillet_radius = 0.5
torque_notch_depth = 3
torque_notch_width = 15
notch_radial_depth = wall_thickness - 0.5
blind_hole_diameter = 4
blind_hole_depth = 10
rib_height = 5
rib_width = 4
rib_count = 4
rib_angle_step = 360 / rib_count
slot_width = 20
slot_height = 5
slot_depth = 2

outer_radius = outer_diameter / 2
inner_radius = inner_diameter / 2
lip_outer_radius = lip_outer_diameter / 2

top_z = cap_height + lip_height

base = cq.Workplane('XY').circle(outer_radius).extrude(cap_height)
inner_bore = cq.Workplane('XY').circle(inner_radius).extrude(cap_height)
result = base.cut(inner_bore)

result = (result.faces('>Z')
          .workplane()
          .circle(lip_outer_radius)
          .circle(outer_radius)
          .extrude(lip_height, combine='s'))

result = (result.faces('>Z')
          .workplane(offset=-0.01)
          .center(inner_radius - notch_radial_depth / 2, 0)
          .rect(notch_radial_depth, torque_notch_width)
          .cutBlind(torque_notch_depth))

result = (result.faces('>Z')
          .workplane()
          .hole(blind_hole_diameter, blind_hole_depth))

result = (result.faces('>Z')
          .workplane()
          .rect(slot_width, slot_height)
          .cutBlind(slot_depth))

for i in range(rib_count):
    angle = i * rib_angle_step
    rib = (cq.Workplane('XY')
           .transformed(offset=(0, 0, cap_height / 2), rotate=(0, 0, angle))
           .center(outer_radius - rib_height / 2, 0)
           .rect(rib_width, rib_height)
           .extrude(rib_height))
    result = result.union(rib)

result = result.edges('|Z').fillet(lip_fillet_radius)
