import cadquery as cq

# Parameters
coupler_length = 80.0
outer_diameter = 30.0
wall_thickness = 2.0
inner_diameter = outer_diameter - 2 * wall_thickness
groove_width = 5.0
groove_depth = 1.0
groove_length = 60.0
thread_major_diameter = outer_diameter + 2 * wall_thickness
thread_length = 10.0

# Base solid cylinder
base = cq.Workplane('XY').circle(outer_diameter / 2).extrude(coupler_length)
# Shell to create hollow tube
hollow = base.shell(-wall_thickness)
# Threaded extensions built from tube faces to ensure solid union
top_ext = (hollow.faces('>Z')
            .workplane()
            .circle(thread_major_diameter / 2)
            .extrude(thread_length))
bottom_ext = (hollow.faces('<Z')
               .workplane()
               .circle(thread_major_diameter / 2)
               .extrude(thread_length))
# Combine extensions with tube (extrude from face already fuses, but we ensure union)
with_ext = top_ext.union(bottom_ext)
# Milled spline groove cutter approximated by rectangular box
outer_radius = outer_diameter / 2
cutter = (cq.Workplane('XY')
          .box(groove_length, groove_width, groove_depth)
          .translate((outer_radius - groove_depth / 2, 0, 0)))
# Subtract groove
result = with_ext.cut(cutter)
