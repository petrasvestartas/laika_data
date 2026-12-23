import cadquery as cq

# Parameters
length = 80.0
width = 40.0
thickness = 8.0
rib_width = 6.0
rib_height = 4.0
hole_diameter = 8.0
hole_offset = 20.0
tab_width = 12.0
tab_height = 20.0
fillet_radius = 0.5
slot_width = 10.0
slot_depth = 15.0

# Base plate
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(thickness)
)

# Central slot cut (through thickness)
result = (
    result.faces(">Z")
    .workplane()
    .center(-length / 4, 0)
    .rect(slot_depth, slot_width)
    .cutBlind(-thickness)
)

# Central rib on top surface (runs along length)
rib = (
    result.faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(rib_width, length)
    .extrude(rib_height)
)
result = result.union(rib)

# Mounting tab at negative X end
tab = (
    result.faces("<X")
    .workplane()
    .rect(tab_width, tab_height)
    .extrude(thickness)
)
result = result.union(tab)

# Threaded hole (through hole) positioned from left end
hole_center_x = -length / 2 + hole_offset
result = (
    result.faces(">Z")
    .workplane()
    .center(hole_center_x, 0)
    .hole(hole_diameter)
)

# Fillet edges for safety
result = result.edges().fillet(fillet_radius)
