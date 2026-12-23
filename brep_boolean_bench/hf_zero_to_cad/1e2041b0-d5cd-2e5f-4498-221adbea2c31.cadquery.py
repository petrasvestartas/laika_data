import cadquery as cq

# Parameters
main_length = 80.0
main_width = 30.0
base_thickness = 8.0
flange_length = 30.0
flange_width = 20.0
flange_offset_x = main_length - flange_length
flange_offset_y = 0.0
double_section_length = 40.0
double_section_width = 20.0
double_section_extra = 6.0
hole_diameter = 6.0
hole_depth = base_thickness + double_section_extra - 2.0
slot_width = 8.0
slot_length = 30.0
slot_offset_x = 20.0
slot_offset_y = (main_width - slot_width) / 2
mount_hole_dia = 4.0
chamfer_dist = 0.8

# Base L bracket (union of two rectangles)
base1 = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(base_thickness)
)
base2 = (
    cq.Workplane("XY")
    .rect(flange_length, flange_width)
    .translate((flange_offset_x, flange_offset_y, 0))
    .extrude(base_thickness)
)
base_bracket = base1.union(base2)

# Double‑thickness reinforcement region (adds extra material on top of the main leg)
reinforcement = (
    cq.Workplane("XY")
    .rect(double_section_length, double_section_width)
    .translate(((main_length - double_section_length) / 2, (main_width - double_section_width) / 2, base_thickness))
    .extrude(double_section_extra)
)
bracket_with_reinf = base_bracket.union(reinforcement)

# Guide slot cut through the main leg (blind to the end of the reinforcement)
slot = (
    cq.Workplane("XY")
    .rect(slot_length, slot_width)
    .translate((slot_offset_x, slot_offset_y, 0))
    .extrude(base_thickness + double_section_extra)
)
bracket_cut_slot = bracket_with_reinf.cut(slot)

# Blind drilled hole in the reinforcement region (non‑through)
blind_hole = (
    cq.Workplane("XY")
    .center(main_length/2, main_width/2)
    .workplane(offset=base_thickness + double_section_extra)
    .circle(hole_diameter/2)
    .extrude(-hole_depth)
)
bracket_hole = bracket_cut_slot.cut(blind_hole)

# Mounting hole pattern on the flange (through holes)
mounting = (
    bracket_hole
    .faces(">Z")
    .workplane()
    .rect(flange_length - 4, flange_width - 4)
    .vertices()
    .hole(mount_hole_dia)
)

# Chamfer edges for safety on all outer vertical edges
final = (
    mounting
    .edges("|Z")
    .chamfer(chamfer_dist)
)

result = final