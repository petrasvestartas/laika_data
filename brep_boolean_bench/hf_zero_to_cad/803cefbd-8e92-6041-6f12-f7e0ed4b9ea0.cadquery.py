import cadquery as cq
outer_diameter = 70
outer_radius = outer_diameter/2
wall_thickness = 4
cap_height = 30
snap_fit_height = 5
snap_fit_thickness = 2
central_hole_diameter = 10
chamfer_len = 1
vent_slot_length = 12
vent_slot_width = 4
vent_slot_depth = 2
vent_angles = [45, 135, 225, 315]
base = cq.Workplane('XY').circle(outer_radius).extrude(cap_height)
snap = base.faces('>Z').workplane().circle(outer_radius + snap_fit_thickness).extrude(snap_fit_height)
result = base.union(snap)
result = result.shell(-wall_thickness)
result = result.faces('>Z').hole(central_hole_diameter)
for ang in vent_angles:
    slot = (cq.Workplane('XY')
            .transformed(offset=(outer_radius + snap_fit_thickness - vent_slot_depth/2, 0, 0), rotate=cq.Vector(0, 0, ang))
            .box(vent_slot_depth, vent_slot_width, vent_slot_length, centered=True))
    result = result.cut(slot)
result = result.edges('>Z').chamfer(chamfer_len)
