import cadquery as cq
import math

handle_length = 80.0
handle_width = 30.0
handle_thickness = 15.0
hole_diameter = 8.0
hole_spacing_x = 15.0
hole_spacing_y = 10.0
hole_margin = 5.0
central_slot_width = 6.0
rib_height = 5.0
rib_thickness = 4.0

base = cq.Workplane("XY").rect(handle_length, handle_width).extrude(handle_thickness)

result = (
    base
    .faces(">Z")
    .workplane()
    .rect(handle_length * 0.9, central_slot_width)
    .cutBlind(handle_thickness)
)

nx = int(math.floor((handle_length - 2 * hole_margin) / hole_spacing_x)) + 1
ny = int(math.floor((handle_width - 2 * hole_margin) / hole_spacing_y)) + 1

result = (
    result
    .faces(">Z")
    .workplane()
    .rarray(hole_spacing_x, hole_spacing_y, nx, ny, center=True)
    .hole(hole_diameter)
)

result = (
    result
    .faces(">Z")
    .workplane()
    .rect(handle_length * 0.6, rib_height)
    .extrude(rib_thickness)
)
