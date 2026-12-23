import cadquery as cq

# Parameters
outer_width = 80.0
outer_height = 80.0
leg_thickness = 20.0
channel_depth = 30.0
wall_thickness = 2.0
hole_diameter = 4.0
hole_spacing = 30.0
hole_offset = 10.0
chamfer_size = 1.0

# L-profile sketch
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(0, outer_height)
    .lineTo(leg_thickness, outer_height)
    .lineTo(leg_thickness, outer_height - leg_thickness)
    .lineTo(outer_width, outer_height - leg_thickness)
    .lineTo(outer_width, outer_height - 2 * leg_thickness)
    .lineTo(leg_thickness, outer_height - 2 * leg_thickness)
    .lineTo(leg_thickness, 0)
    .close()
)

# Extrude and shell
result = (
    profile
    .extrude(channel_depth)
    .shell(-wall_thickness, kind="intersection")
)

# Chamfer outer edges parallel to Z
result = result.edges("|Z").chamfer(chamfer_size)

# Screw holes on vertical outer face (+X)
result = (
    result
    .faces(">X")
    .workplane()
    .center(0, -outer_height/2 + hole_offset + hole_spacing/2)
    .pushPoints([(0, -hole_spacing/2), (0, hole_spacing/2)])
    .hole(hole_diameter)
)

# Screw holes on horizontal outer face (+Y)
result = (
    result
    .faces(">Y")
    .workplane()
    .center(-outer_width/2 + hole_offset + hole_spacing/2, 0)
    .pushPoints([(-hole_spacing/2, 0), (hole_spacing/2, 0)])
    .hole(hole_diameter)
)
