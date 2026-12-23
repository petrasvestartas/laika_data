
import cadquery as cq

# Primary dimensions (max 100 units)
plate_length = 80.0          # length of bracket
plate_width = 40.0           # width of bracket
plate_thickness = 6.0        # base thickness
slot_width = 20.0            # width of central slot
slot_length = 30.0           # length of slot along width direction
fillet_radius = 5.0          # radius for outer corner fillet
tap_hole_diameter = 5.0      # clearance diameter for set‑screw hole
tap_hole_cbore_diameter = 9.0  # counterbore diameter for set‑screw head
tap_hole_cbore_depth = 3.0   # counterbore depth
rib_height = 12.0            # height of reinforcing rib (out of plane)
rib_thickness = 4.0          # thickness of rib base
rib_extension = 15.0         # rib extension behind the base plate
laser_text = "BRKT"          # laser‑etched identifier
laser_text_height = 5.0      # characteristic height of text
laser_text_depth = 0.5       # depth of engraving
chamfer_distance = 0.8       # chamfer size for safety edges

# Base plate
result = (
    cq.Workplane("XY")
    .box(plate_length, plate_width, plate_thickness)
)

# Central slot (through thickness)
result = (
    result
    .faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(slot_length, slot_width)
    .cutBlind(-plate_thickness)
)

# Counter‑bored set‑screw hole offset from centre
result = (
    result
    .faces(">Z")
    .workplane()
    .center(-plate_length/4, 0)
    .cboreHole(tap_hole_diameter, tap_hole_cbore_diameter, tap_hole_cbore_depth)
)

# Reinforcing rib created as separate solid and united
rib = (
    cq.Workplane("XY")
    .box(rib_thickness, rib_height, rib_extension)
    .translate((plate_length/4, 0, -plate_thickness/2 - rib_extension/2))
)
result = result.union(rib)

# Fillet the outer corner opposite the slot for stress relief
result = (
    result
    .edges("|Z and >X and >Y")
    .fillet(fillet_radius)
)

# Chamfer slot side edges for safety (vertical edges of slot)
result = (
    result
    .edges("|Z and (<<X or <<Y)")
    .chamfer(chamfer_distance)
)

# Laser‑etched identification on front face
result = (
    result
    .faces(">Z")
    .workplane()
    .center(0, plate_width/4)
    .text(laser_text, laser_text_height, laser_text_depth, cut=True)
)
