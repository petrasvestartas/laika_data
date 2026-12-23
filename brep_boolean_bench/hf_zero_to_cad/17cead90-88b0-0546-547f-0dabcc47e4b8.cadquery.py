import cadquery as cq

bottom_width = 40.0
top_width = 60.0
column_height = 80.0
middle_height = column_height / 2.0
fillet_radius = 2.0
hole_diameter = 5.0
hole_offset = 8.0
rib_width = 6.0
rib_height = 4.0
base_plate_width = 80.0
base_plate_length = 80.0
base_plate_thickness = 6.0

base = (cq.Workplane("XY")
    .rect(base_plate_width, base_plate_length)
    .extrude(base_plate_thickness)
)

# Lower straight segment using extrusion (prism)
seg1 = (cq.Workplane("XY")
    .rect(bottom_width, bottom_width)
    .extrude(middle_height)
)

# Upper tapered segment using loft
seg2 = (cq.Workplane("XY")
    .rect(bottom_width, bottom_width)
    .workplane(offset=middle_height)
    .rect(top_width, top_width)
    .loft(combine=True)
)

seg1 = seg1.edges("|Z").fillet(fillet_radius)

column = seg1.union(seg2)

rib_profile = (cq.Workplane("YZ")
    .rect(rib_width, column_height)
    .extrude(rib_height)
)

ribs = (cq.Workplane("XY")
    .add(rib_profile.translate((bottom_width/2 + rib_height/2, 0, column_height/2)))
    .add(rib_profile.translate((-bottom_width/2 - rib_height/2, 0, column_height/2)))
    .add(rib_profile.translate((0, bottom_width/2 + rib_height/2, column_height/2)))
    .add(rib_profile.translate((0, -bottom_width/2 - rib_height/2, column_height/2)))
)

assembled = base.union(column).union(ribs)

assembled = (assembled.faces(">Z")
    .workplane()
    .pushPoints([
        (hole_offset, hole_offset),
        (-hole_offset, hole_offset),
        (hole_offset, -hole_offset),
        (-hole_offset, -hole_offset)
    ])
    .hole(hole_diameter)
)

result = assembled