import math
import cadquery as cq
plate_length = 80.0
plate_width = 60.0
plate_thickness = 5.0
rib_height = 8.0
rib_width = 6.0
rib_side_offset = plate_width / 3.0
chamfer_dist = 0.8
hole_diameter = 5.0
hole_offset = 8.0
pocket_length = 30.0
pocket_width = 20.0
pocket_depth = 3.0
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)
hole_pts = [
    (-plate_length/2 + hole_offset, -plate_width/2 + hole_offset),
    ( plate_length/2 - hole_offset, -plate_width/2 + hole_offset),
    (-plate_length/2 + hole_offset,  plate_width/2 - hole_offset),
    ( plate_length/2 - hole_offset,  plate_width/2 - hole_offset),
]
result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(hole_pts)
    .hole(hole_diameter)
)
result = (
    result.faces(">Z")
    .workplane()
    .rect(pocket_length, pocket_width)
    .cutBlind(-pocket_depth)
)
origin_x = -plate_length/2
origin_y = -plate_width/2
start = (0.0, 0.0)
end = (plate_length, rib_side_offset)
dx = end[0] - start[0]
dy = end[1] - start[1]
length = math.hypot(dx, dy)
perp = (-dy/length, dx/length)
offset = (perp[0]*rib_width/2.0, perp[1]*rib_width/2.0)
pts = [
    (start[0]+offset[0], start[1]+offset[1]),
    (end[0]+offset[0],   end[1]+offset[1]),
    (end[0]-offset[0],   end[1]-offset[1]),
    (start[0]-offset[0], start[1]-offset[1]),
]
rib = (
    cq.Workplane("XY")
    .workplane(origin=(origin_x, origin_y), offset=plate_thickness)
    .polyline(pts)
    .close()
    .extrude(rib_height)
    .edges("|Z")
    .chamfer(chamfer_dist)
)
result = result.union(rib)
