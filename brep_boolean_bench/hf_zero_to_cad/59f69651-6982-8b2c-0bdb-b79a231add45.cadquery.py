import cadquery as cq

# Parameters
housing_total_height = 90.0
section_height = 15.0
num_sections = int(housing_total_height / section_height)
outer_width_initial = 60.0
outer_depth_initial = 40.0
width_scale_factor = 0.85
depth_scale_factor = 0.9
wall_thickness = 5.0
port_width = 20.0
port_depth = 10.0
port_height = 30.0
bolt_hole_diameter = 6.0
bolt_hole_offset_x = 25.0
bolt_hole_offset_y = 0.0
chamfer_size = 2.0

# Outer loft
outer = cq.Workplane('XY').rect(outer_width_initial, outer_depth_initial)
current_width = outer_width_initial
current_depth = outer_depth_initial
for i in range(1, num_sections + 1):
    current_width *= width_scale_factor
    current_depth *= depth_scale_factor
    outer = outer.workplane(offset=section_height * i).rect(current_width, current_depth)
outer = outer.loft(combine=True)

# Inner cavity loft
inner_width_initial = outer_width_initial - 2 * wall_thickness
inner_depth_initial = outer_depth_initial - 2 * wall_thickness
inner = cq.Workplane('XY').rect(inner_width_initial, inner_depth_initial)
inner_width = inner_width_initial
inner_depth = inner_depth_initial
for i in range(1, num_sections + 1):
    inner_width *= width_scale_factor
    inner_depth *= depth_scale_factor
    inner = inner.workplane(offset=section_height * i).rect(inner_width, inner_depth)
inner = inner.loft(combine=True)

# Subtract inner cavity
result = outer.cut(inner)

# Recessed port on side (-X)
port = (cq.Workplane('YZ')
        .center(0, housing_total_height/2 - port_height/2)
        .rect(port_width, port_height)
        .extrude(port_depth)
        .translate((-outer_width_initial/2 + wall_thickness, 0, 0)))
result = result.cut(port)

# Bolt hole on top surface
result = (result.faces('>Z')
          .workplane()
          .center(bolt_hole_offset_x, bolt_hole_offset_y)
          .hole(bolt_hole_diameter))

# Chamfer vertical edges for safety
result = result.edges('|Z').chamfer(chamfer_size)
