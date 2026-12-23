import cadquery as cq

# Parameters
bar_length = 80.0
bar_width = 30.0
bar_thickness = 10.0
slot_width = 12.0
slot_depth = 4.0
clearance_hole_dia = 5.0
clearance_hole_spacing = 12.0
clearance_hole_count = 5
clearance_margin = 5.0
end_hole_dia = 6.0
end_hole_spacing = 20.0
chamfer_distance = 0.8

# Base bar
base = cq.Workplane("XY").rect(bar_length, bar_width).extrude(bar_thickness)

# Longitudinal bearing retainer slot (full length)
slot = (
    base
    .faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(bar_length, slot_width)
    .cutBlind(-slot_depth)
)
# Chamfer the vertical edges of the slot
slot = (
    slot
    .edges("|Z and >Y")
    .chamfer(chamfer_distance)
)

# Clearance holes on the top face, spaced along length, offset from slot
clearance_holes = (
    slot
    .faces(">Z")
    .workplane()
    .center(0, slot_width / 2 + clearance_margin)
    .rarray(clearance_hole_spacing, 0, clearance_hole_count, 1)
    .hole(clearance_hole_dia)
)

# Mounting holes on each end face (two holes per end)
mount_holes_neg = (
    clearance_holes
    .faces("<X")
    .workplane()
    .center(0, 0)
    .rarray(end_hole_spacing, 0, 2, 1)
    .hole(end_hole_dia)
)
result = (
    mount_holes_neg
    .faces(">X")
    .workplane()
    .center(0, 0)
    .rarray(end_hole_spacing, 0, 2, 1)
    .hole(end_hole_dia)
)
