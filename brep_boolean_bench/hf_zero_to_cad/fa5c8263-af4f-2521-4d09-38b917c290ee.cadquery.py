import cadquery as cq

# Dimensional parameters (max 100 units)
base_width = 80.0
base_length = 60.0
base_height = 20.0
wall_thickness = 2.0
fin_height = 15.0
fin_thickness = 3.0
fin_spacing = 5.0
mount_hole_diameter = 5.0
mount_hole_depth = 12.0
slot_width = 4.0
slot_length = 30.0
slot_depth = 1.5  # pocket depth less than wall thickness

# Base shell (thin-walled box)
outer = cq.Workplane("XY").box(base_width, base_length, base_height)
inner_width = base_width - 2 * wall_thickness
inner_length = base_length - 2 * wall_thickness
inner_height = base_height - wall_thickness
inner = (
    cq.Workplane("XY")
    .box(inner_width, inner_length, inner_height)
    .translate((0, 0, wall_thickness / 2))
)
result = outer.cut(inner)

# External fins on top surface (embedded for reliable union) 
available_width = base_width - 2 * wall_thickness
fin_span = fin_thickness + fin_spacing
fin_count = int((available_width + fin_spacing) // fin_span)
if fin_count < 1:
    fin_count = 1
# Create fins as a separate object then union
fins = (
    cq.Workplane("XY")
    .rarray(fin_span, 0, fin_count, 1)
    .rect(fin_thickness, base_length - 2 * wall_thickness)
    .extrude(fin_height + 0.5)
    .translate((0, 0, base_height / 2 - 0.5))
)
result = result.union(fins)

# Central tapped mounting hole (through top)
result = (
    result.faces(">Z")
    .workplane()
    .circle(mount_hole_diameter / 2)
    .cutBlind(-mount_hole_depth)
)

# Cable routing recessed slots on side faces (pockets)
result = result.faces(">X").workplane().rect(slot_width, slot_length).cutBlind(-slot_depth)
result = result.faces("<X").workplane().rect(slot_width, slot_length).cutBlind(-slot_depth)

# Small fillet on fin roots for safety
result = result.faces("<Z").edges().fillet(0.4)
