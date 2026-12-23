import cadquery as cq
import math

outer_radius = 15.0
wall_thickness = 2.0
inner_radius = outer_radius - wall_thickness
bellows_length = 30.0
segments = 3
segment_len = bellows_length / segments
twist_total = 30.0
twist_step = twist_total / segments
fillet_radius = 0.9
flange_extra = 5.0
flange_thickness = 4.0
hole_diameter = 4.0
hole_pattern_radius = outer_radius + 2.0
rib_width = 3.0
rib_thickness = 1.5
rib_spacing = 6.0

wp_outer = cq.Workplane()
for i in range(segments + 1):
    z = i * segment_len
    angle = i * twist_step
    wp_outer = wp_outer.transformed(offset=(0, 0, z), rotate=(0, 0, angle)).circle(outer_radius).wire()
outer_body = wp_outer.loft()

wp_inner = cq.Workplane()
for i in range(segments + 1):
    z = i * segment_len
    angle = i * twist_step
    wp_inner = wp_inner.transformed(offset=(0, 0, z), rotate=(0, 0, angle)).circle(inner_radius).wire()
inner_body = wp_inner.loft()

bellows_shell = outer_body.cut(inner_body)
filleted_bellows = bellows_shell.edges().fillet(fillet_radius)

flange_bottom = cq.Workplane("XY").circle(outer_radius + flange_extra).extrude(flange_thickness)
flange_top = cq.Workplane("XY").workplane(offset=bellows_length).circle(outer_radius + flange_extra).extrude(flange_thickness)

hole_angles = [0, 90, 180, 270]
hole_points = [(hole_pattern_radius * math.cos(math.radians(a)), hole_pattern_radius * math.sin(math.radians(a))) for a in hole_angles]
bottom_flange = flange_bottom.faces(">Z").workplane().pushPoints(hole_points).hole(hole_diameter)
top_flange = flange_top.faces("<Z").workplane().pushPoints(hole_points).hole(hole_diameter)

assembly = filleted_bellows.union(bottom_flange).union(top_flange)

rib_profile = (
    cq.Workplane("XZ")
    .polyline([(0, 0), (rib_width, 0), (rib_width, rib_thickness), (0, rib_thickness), (0, 0)])
    .close()
    .extrude(bellows_length)
)

rib = rib_profile.translate((outer_radius - rib_width - 1, 0, 0))
num_ribs = int(bellows_length / rib_spacing)
rib_array = rib
for i in range(1, num_ribs):
    rib_array = rib_array.union(rib.translate((0, 0, i * rib_spacing)))

result = assembly.union(rib_array)