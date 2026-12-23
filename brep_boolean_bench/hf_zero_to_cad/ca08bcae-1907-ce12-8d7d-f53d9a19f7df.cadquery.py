import cadquery as cq

width = 80
height = 60
thickness = 5
recess_depth = 2
fillet_radius = 0.5
tab_width = 12
tab_height = 20
vent_offset = 10
slot_width = 4
slot_height = 10
slot_spacing = 6
tab_hole_diameter = 4
tab_hole_offset = 5
rib_height = 1

# Base plate
plate = cq.Workplane('XY').rect(width, height).extrude(thickness)
# Left mounting tab
left_tab = cq.Workplane('XY').center(-width/2 - tab_width/2, 0).rect(tab_width, tab_height).extrude(thickness)
# Right mounting tab
right_tab = cq.Workplane('XY').center(width/2 + tab_width/2, 0).rect(tab_width, tab_height).extrude(thickness)
# Combine base and tabs
result = plate.union(left_tab).union(right_tab)
# Recessed vent panel
result = (result.faces('>Z').workplane()
    .center(0, 0)
    .rect(width - 2*vent_offset, height - 2*vent_offset)
    .cutBlind(-recess_depth))
# Fillet vertical edges
result = result.edges('|Z').fillet(fillet_radius)
# Vent slots pattern cutting through full thickness
result = (result.faces('>Z').workplane()
    .center(0, 0)
    .rect(slot_width, slot_height)
    .rarray((slot_width+slot_spacing), (slot_height+slot_spacing),
            int((width-2*vent_offset)/(slot_width+slot_spacing)),
            int((height-2*vent_offset)/(slot_height+slot_spacing)),
            center=True)
    .cutBlind(-thickness))
# Holes in left tab
result = (result.faces('<X').workplane()
    .center(tab_width/2 - tab_hole_offset, 0)
    .hole(tab_hole_diameter))
# Holes in right tab
result = (result.faces('>X').workplane()
    .center(-(tab_width/2 - tab_hole_offset), 0)
    .hole(tab_hole_diameter))
# Ribs for stiffness on top surface
rib1 = (cq.Workplane('XY')
    .center(0, height/4)
    .rect(width-20, rib_height)
    .extrude(rib_height))
rib2 = (cq.Workplane('XY')
    .center(0, -height/4)
    .rect(width-20, rib_height)
    .extrude(rib_height))
result = result.union(rib1).union(rib2)
