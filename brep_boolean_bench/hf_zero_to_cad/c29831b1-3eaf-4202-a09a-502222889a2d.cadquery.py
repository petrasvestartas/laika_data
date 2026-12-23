import cadquery as cq

inner_diameter = 40
wall_thickness = 5
outer_diameter = inner_diameter + 2 * wall_thickness
retainer_width = 20
rib_height = 4
rib_width = 6
rib_count = 8
slot_width = 5
slot_length = 30
slot_depth_factor = 0.4
slot_depth = retainer_width * slot_depth_factor

# Base cylinder with inner bore
base = cq.Workplane('XY').circle(outer_diameter / 2).extrude(retainer_width)
base = base.faces('>Z').workplane().hole(inner_diameter)

# Rib protrusions around outer periphery
rib_profile = (cq.Workplane('XY')
               .polarArray(radius=(outer_diameter / 2) + rib_height / 2,
                           startAngle=0,
                           count=rib_count,
                           angle=360)
               .rect(rib_width, rib_height)
               .extrude(retainer_width))
result = base.union(rib_profile)

# Mounting slots with rounded ends, partial depth
slots = (cq.Workplane('XY')
         .polarArray(radius=(outer_diameter / 2) + rib_height / 2,
                     startAngle=0,
                     count=2,
                     angle=180)
         .slot2D(slot_width, slot_length)
         .extrude(slot_depth))
result = result.cut(slots)
