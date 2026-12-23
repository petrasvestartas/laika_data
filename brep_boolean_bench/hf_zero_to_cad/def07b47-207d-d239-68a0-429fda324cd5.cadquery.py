import cadquery as cq

length = 50.0
width = 30.0
thickness = 10.0
lip_height = 5.0
lip_offset = 2.0
lip_width = 3.0
lip_length = length - 2 * lip_offset
hole_dia = 4.0
hole_spacing_x = 15.0
hole_spacing_y = 10.0
hole_cols = 2
hole_rows = 2
hole_depth = 6.0
chamfer = 1.0

base = cq.Workplane('XY').rect(length, width).extrude(thickness)

lip = (cq.Workplane('XY')
       .center(0, (width/2) - lip_offset - (lip_width/2))
       .rect(lip_length, lip_width)
       .extrude(lip_height))

bracket = base.union(lip)

bracket = (bracket.faces('>Z').workplane()
           .rarray(hole_spacing_x, hole_spacing_y, hole_cols, hole_rows)
           .hole(hole_dia, hole_depth))

bracket = bracket.edges('>Y').chamfer(chamfer)

result = bracket