import cadquery as cq

bracket_length = 70.0
bracket_width = 40.0
bracket_thickness = 8.0
edge_margin = 5.0
mount_hole_diameter = 4.5
mount_hole_offset = 10.0
clearance_hole_diameter = 8.0
rib_height = 2.0
rib_width = 5.0
rib_spacing = 12.0
etch_depth = 0.8
etch_pocket_width = 2.0
etch_pocket_height = 1.0
etch_spacing_x = 5.0
etch_spacing_y = 3.0

base = (
    cq.Workplane("XY")
    .rect(bracket_length, bracket_width)
    .extrude(bracket_thickness)
)

mount_pts = [
    (mount_hole_offset, mount_hole_offset),
    (bracket_length - mount_hole_offset, mount_hole_offset),
    (mount_hole_offset, bracket_width - mount_hole_offset),
    (bracket_length - mount_hole_offset, bracket_width - mount_hole_offset),
]
base = (
    base
    .faces(">Z")
    .workplane()
    .pushPoints(mount_pts)
    .hole(mount_hole_diameter)
)

clearance_center = (bracket_length / 2, bracket_width / 2)
base = (
    base
    .faces(">Z")
    .workplane()
    .center(*clearance_center)
    .hole(clearance_hole_diameter)
)

available_length = bracket_length - 2 * edge_margin
num_ribs = int(available_length // rib_spacing) + 1
gap_width = rib_spacing - rib_width
num_gaps = max(num_ribs - 1, 0)
if num_gaps > 0:
    gap_x_positions = [
        edge_margin + rib_width + i * rib_spacing + gap_width / 2
        for i in range(num_gaps)
    ]
    base = (
        base
        .faces("<Z")
        .workplane(invert=True)
        .pushPoints([(x, bracket_width / 2) for x in gap_x_positions])
        .rect(gap_width, bracket_width)
        .cutBlind(rib_height)
    )

x_start = edge_margin + etch_pocket_width / 2
x_end = bracket_length - edge_margin - etch_pocket_width / 2
y_start = edge_margin + etch_pocket_height / 2
y_end = bracket_width - edge_margin - etch_pocket_height / 2
x_vals = []
xi = x_start
while xi <= x_end:
    x_vals.append(xi)
    xi += etch_spacing_x
y_vals = []
yi = y_start
while yi <= y_end:
    y_vals.append(yi)
    yi += etch_spacing_y
pattern_pts = [(x, y) for x in x_vals for y in y_vals]
base = (
    base
    .faces(">Z")
    .workplane()
    .pushPoints(pattern_pts)
    .rect(etch_pocket_width, etch_pocket_height)
    .cutBlind(etch_depth)
)

result = base