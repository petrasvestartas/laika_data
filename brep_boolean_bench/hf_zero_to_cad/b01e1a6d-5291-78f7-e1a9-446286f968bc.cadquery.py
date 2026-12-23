import cadquery as cq

# Parameters
width = 60.0
length = 40.0
thick = 12.0
bearing_outer = 30.0
bearing_inner = 15.0
seat_depth = 8.0
slot_len = 30.0
slot_wid = 6.0
slot_depth = 6.0
tap_hole_d = 4.2
tap_x = 20.0
tap_y = 0.0
chamfer = 0.8
rib_h = 4.0
rib_w = 3.0
rib_positions = [(-10.0, 0.0), (10.0, 0.0)]  # two ribs left/right of centre

# Composite sketch (rectangle + two circles)
sketch = (
    cq.Sketch()
    .rect(width, length)
    .circle(bearing_outer / 2)
    .circle(bearing_inner / 2)
)

# Extrude base block
result = (
    cq.Workplane("XY")
    .placeSketch(sketch)
    .extrude(thick)
)

# Chamfer top perimeter edges for safety
result = result.faces(">Z").edges().chamfer(chamfer)

# Blind pocket for bearing outer race
result = (
    result.faces(">Z").workplane()
    .center(0, 0)
    .hole(bearing_outer, seat_depth)
)

# Through shaft clearance
result = (
    result.faces(">Z").workplane()
    .center(0, 0)
    .hole(bearing_inner)
)

# Tapped M5 adjustment hole on top face
result = (
    result.faces(">Z").workplane()
    .center(tap_x, tap_y)
    .hole(tap_hole_d)
)

# Add two ribs for stiffness
rib = (
    cq.Workplane("XY")
    .rect(rib_w, rib_h)
    .extrude(thick / 2)
    .translate((0, 0, thick / 4))
)

for pos in rib_positions:
    result = result.union(rib.translate((pos[0], pos[1], 0)))

# Blind relief slot on +X side face
result = (
    result.faces(">X").workplane()
    .center(0, 0)
    .rect(slot_wid, slot_len)
    .cutBlind(slot_depth)
)
