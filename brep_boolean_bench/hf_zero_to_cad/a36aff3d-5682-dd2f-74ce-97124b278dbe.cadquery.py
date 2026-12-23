import cadquery as cq

# Parameters
beam_length = 80.0
beam_height = 40.0
beam_width = 60.0
flange_thickness = 5.0
web_thickness = 4.0
channel_width = 12.0
channel_depth = 6.0
hole_diameter = 5.0
hole_edge_margin = 10.0
chamfer_distance = 1.0

# Half I-beam profile points (Y,Z)
half_profile = [
    (0, -beam_height / 2),
    (web_thickness, -beam_height / 2),
    (web_thickness, -beam_height / 2 + flange_thickness),
    (beam_width / 2, -beam_height / 2 + flange_thickness),
    (beam_width / 2, beam_height / 2 - flange_thickness),
    (web_thickness, beam_height / 2 - flange_thickness),
    (web_thickness, beam_height / 2),
    (0, beam_height / 2)
]

# Create full I-beam by mirroring half profile and extrude
beam = (
    cq.Workplane("front")
    .polyline(half_profile)
    .mirrorY()
    .extrude(beam_length)
)

# Apply chamfer to outer edges
beam = beam.edges().chamfer(chamfer_distance)

# Cable channel pocket on start face (<X)
beam = (
    beam.faces("<X")
    .workplane()
    .center(web_thickness / 2, 0)
    .rect(channel_width, channel_depth)
    .cutBlind(-channel_depth)
)

# Mounting holes on top flange (>Z face)
hole_positions_y = [
    -beam_width / 2 + hole_edge_margin,
    beam_width / 2 - hole_edge_margin
]
hole_position_z = beam_height / 2 - flange_thickness / 2

result = (
    beam.faces(">Z")
    .workplane()
    .pushPoints([(y, hole_position_z) for y in hole_positions_y])
    .hole(hole_diameter)
)
