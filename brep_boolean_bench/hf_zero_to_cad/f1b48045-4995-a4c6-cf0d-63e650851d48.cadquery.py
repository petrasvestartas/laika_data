import cadquery as cq

cover_length = 80
cover_width = 50
cover_thickness = 5
lip_depth = 6
lip_height = 4
lip_chamfer = 0.5
hole_diameter = 4
hole_offset_x = 12
hole_offset_y = 10
rib_width = 10
rib_height = 2
rib_length = cover_width - 2*hole_offset_y

base = cq.Workplane("XY").rect(cover_length, cover_width).extrude(cover_thickness)

lip = (cq.Workplane("XY")
       .center(0, (cover_width/2)+(lip_depth/2))
       .rect(cover_length, lip_depth)
       .extrude(lip_height))

combined = base.union(lip).edges(">Y").chamfer(lip_chamfer)

hole_pts = [
    [-cover_length/2 + hole_offset_x,  cover_width/2 - hole_offset_y],
    [ cover_length/2 - hole_offset_x,  cover_width/2 - hole_offset_y],
    [-cover_length/2 + hole_offset_x, -cover_width/2 + hole_offset_y],
    [ cover_length/2 - hole_offset_x, -cover_width/2 + hole_offset_y]
]

combined = combined.faces(">Z").workplane().pushPoints(hole_pts).hole(hole_diameter)

combined = combined.faces("<Z").workplane().center(0,0).rect(rib_width, rib_length).extrude(-rib_height)

result = combined