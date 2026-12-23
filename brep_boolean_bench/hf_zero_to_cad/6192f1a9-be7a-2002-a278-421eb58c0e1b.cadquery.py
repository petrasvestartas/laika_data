import cadquery as cq

# Parameters
channel_length = 100.0
channel_height = 20.0
wall_thickness = 1.5
void_width = 40.0
void_height = 10.0
hole_diameter = 2.2
hole_count = 7
hole_spacing = (channel_length - 2*wall_thickness - 2*5.0 - hole_count*hole_diameter) / (hole_count - 1)
hole_offset_from_wall = wall_thickness + 5.0
chamfer_distance = 0.5

# Base solid: rectangular block
base = (
    cq.Workplane("XZ")
    .lineTo(channel_length, 0)
    .lineTo(channel_length, channel_height)
    .lineTo(0, channel_height)
    .close()
    .extrude(30)  # extrusion width (Y direction) kept as 30 for decent size
)

# Shell to create thin-walled channel (open on one side?) use shell with -wall_thickness on all faces except top? We'll shell interior.
# Create thin-walled rectangular tube open on the top (no top face). We'll start with solid, then remove top face by cutting.
# Create top cut to open the channel
open_cut = (
    cq.Workplane("XZ")
    .workplane(offset=0)
    .rect(channel_length - 2*wall_thickness, channel_height - wall_thickness)
    .extrude(30)
)

hollow = base.cut(open_cut)

# Shell the remaining walls to achieve uniform thickness (optional, but we already have thickness). We'll instead shell the solid to ensure uniform thin walls.
# Using shell with internal void will produce thinner walls; but we already have thickness.
# For demonstration, we apply a small shell on the interior faces to reinforce thinness.
# Identify interior faces by direction: faces with normal +Z or -Z? We'll shell all faces inward.
hollow = hollow.shell(-wall_thickness)

# Add internal rectangular void centered in the channel
void = (
    cq.Workplane("XZ")
    .center(0, wall_thickness + (channel_height - void_height)/2)
    .rect(void_width, void_height)
    .extrude(30)
)

result = hollow.cut(void)

# Add row of seven M2 clearance holes on inner bottom face
for i in range(hole_count):
    x_pos = hole_offset_from_wall + i * (hole_diameter + hole_spacing)
    result = (
        result.faces("<Z")
        .workplane(centerOption="CenterOfMass")
        .moveTo(x_pos, wall_thickness/2)
        .hole(hole_diameter)
    )

# Chamfer outer edges for safety
result = result.edges(">X or <X or >Z or <Z").chamfer(chamfer_distance)
