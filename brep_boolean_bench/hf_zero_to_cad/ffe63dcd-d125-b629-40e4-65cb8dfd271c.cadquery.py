import cadquery as cq
import math
hex_flat_to_flat = 80.0
frame_thickness = 20.0
vertex_fillet_radius = 3.0
wall_thickness = 5.0
central_hole_diameter = 12.0
central_hole_depth = 15.0
countersink_hole_diameter = 4.0
countersink_depth = 3.0
countersink_angle = 82.0
pattern_radius = 30.0
rib_height = 5.0
rib_width = 5.0
rib_length = hex_flat_to_flat - 2 * wall_thickness - 10.0
hex_radius = hex_flat_to_flat / math.sqrt(3)
base = (cq.Workplane("XY")
        .polygon(6, hex_radius)
        .extrude(frame_thickness)
        .shell(wall_thickness)
       )
filleted = base.edges("|Z").fillet(vertex_fillet_radius)
with_holes = (filleted
              .faces(">Z")
              .workplane()
              .hole(central_hole_diameter, central_hole_depth)
              .faces(">Z")
              .workplane()
              .polarArray(radius=pattern_radius, startAngle=0, count=8, angle=360)
              .cskHole(countersink_hole_diameter, countersink_depth, countersink_angle)
             )
with_rib = (with_holes
            .faces(">Z")
            .workplane()
            .rect(rib_length, rib_width)
            .extrude(rib_height)
           )
result = with_rib
