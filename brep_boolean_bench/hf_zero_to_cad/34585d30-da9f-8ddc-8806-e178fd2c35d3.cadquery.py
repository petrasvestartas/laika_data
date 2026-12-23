import cadquery as cq

bracket_length = 80.0
bracket_width = 40.0
bracket_thickness = 8.0
cutout_length = 50.0
cutout_width = 20.0
clearance_hole_diameter = 6.0
edge_fillet_radius = 2.0
edge_margin = 8.0
hole_rows = 3
hole_cols = 2
hole_pitch_y = (bracket_width - 2 * edge_margin) / (hole_rows - 1) if hole_rows > 1 else 0
hole_pitch_x = (bracket_length - 2 * edge_margin) / (hole_cols - 1) if hole_cols > 1 else 0
hole_points = []
for i in range(hole_rows):
    for j in range(hole_cols):
        x = -bracket_length/2 + edge_margin + j * hole_pitch_x
        y = -bracket_width/2 + edge_margin + i * hole_pitch_y
        hole_points.append((x, y))
rib_width = 4.0
rib_height = 2.0
rib_length = bracket_width - 2 * edge_margin
rib_positions = [(-bracket_length/2 + edge_margin/2, 0), (bracket_length/2 - edge_margin/2, 0)]
base = (cq.Workplane('XY')
        .rect(bracket_length, bracket_width)
        .extrude(bracket_thickness)
        .edges('|Z')
        .fillet(edge_fillet_radius))
result = (base
          .faces('>Z')
          .workplane()
          .rect(cutout_length, cutout_width)
          .cutBlind(-bracket_thickness)
          .faces('>Z')
          .workplane()
          .pushPoints(hole_points)
          .hole(clearance_hole_diameter)
          .faces('<Z')
          .workplane()
          .pushPoints(rib_positions)
          .rect(rib_width, rib_length)
          .extrude(rib_height))
