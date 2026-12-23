import cadquery as cq

# ======================
# Parameters (all dimensions <= 100 units)
# ======================
bracket_length = 80.0          # Y dimension
bracket_width = 40.0           # X dimension
bracket_thickness = 6.0        # Z dimension
slot_width = 10.0
slot_length = 30.0
mount_hole_diameter = 4.0      # drill size for M3 clearance
mount_spacing_x = 30.0
mount_spacing_y = 60.0
central_hole_diameter = 20.0
fillet_radius = 1.0
hex_side = 3.0                 # distance from centre to a vertex of the outer hexagon (approx side length)
hex_wall = 0.8                 # desired wall thickness of honeycomb
hex_rows = 6
hex_cols = 4

# ======================
# Base plate with a centered slot (composite sketch)
# ======================
base = (
    cq.Workplane("XY")
    .rect(bracket_width, bracket_length)
    .extrude(bracket_thickness)
)
# Cut a rectangular slot through the thickness
slot = (
    cq.Workplane("XY")
    .center(0, bracket_length / 4)
    .rect(slot_width, slot_length)
    .extrude(bracket_thickness + 0.2)
)
base = base.cut(slot)

# ======================
# Mounting holes (four through holes at defined offsets)
# ======================
mount_pts = [
    (-mount_spacing_x / 2, -mount_spacing_y / 2),
    ( mount_spacing_x / 2, -mount_spacing_y / 2),
    (-mount_spacing_x / 2,  mount_spacing_y / 2),
    ( mount_spacing_x / 2,  mount_spacing_y / 2),
]
base = (
    base
    .faces('>Z')
    .workplane()
    .pushPoints(mount_pts)
    .hole(mount_hole_diameter)
)

# ======================
# Central through hole
# ======================
base = base.faces('>Z').workplane().hole(central_hole_diameter)

# ======================
# Fillet inner corner of the central hole (vertical edge where hole meets side wall)
# ======================
base = base.edges('|Z').fillet(fillet_radius)

# ======================
# Helper to create a hexagonal void prism (inner hexagon for honeycomb)
# ======================
def hex_void_prism(vertex_radius, thickness):
    # vertex_radius is distance from centre to a vertex of the void hexagon
    return (
        cq.Workplane('XY')
        .polygon(6, vertex_radius)
        .extrude(thickness + 0.2)
    )

# ======================
# Construct honeycomb lattice as a subtraction volume
# ======================
hex_void_radius = hex_side - hex_wall  # inner void radius
hex_height = (3 ** 0.5) * hex_side    # vertical distance between parallel sides
x_step = 1.5 * hex_side               # horizontal pitch (flat-to-flat distance * 3/4)
y_step = hex_height * 0.5            # vertical stagger pitch

honeycomb = cq.Workplane('XY')
for row in range(hex_rows):
    for col in range(hex_cols):
        x_offset = col * x_step + (row % 2) * (x_step / 2)
        y_offset = row * y_step - (hex_rows - 1) * y_step / 2  # centre the grid
        # Keep the voids inside the bracket envelope with a margin
        if (
            -bracket_width / 2 + hex_side < x_offset < bracket_width / 2 - hex_side and
            -bracket_length / 2 + hex_side < y_offset < bracket_length / 2 - hex_side
        ):
            honeycomb = honeycomb.union(
                hex_void_prism(hex_void_radius, bracket_thickness)
                .translate((x_offset, y_offset, 0))
            )

# Subtract honeycomb voids to leave a lattice structure
result = base.cut(honeycomb)
