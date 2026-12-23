import cadquery as cq

# Parameters
overall_length = 70
base_radius = 15
wall_thickness = 2
tip_radius = 5
chamfer_size = 0.8
rib_count = 12
rib_thickness = 0.6
rib_depth = 2.0
rib_height = 4.0

# Helper for chaining

def firstSolid(self):
    return self.newObject([self.findSolid()])

cq.Workplane.firstSolid = firstSolid

# Composite profile (outer contour + inner contour) for a hollow knob
outer_pts = [
    (base_radius, 0),
    (base_radius, overall_length * 0.4),
    (tip_radius + wall_thickness, overall_length * 0.4),
    (tip_radius + wall_thickness, overall_length),
    (tip_radius, overall_length),
]
# Inner contour without duplicating the tip point
inner_pts = [
    (tip_radius, overall_length * 0.4),
    (base_radius - wall_thickness, overall_length * 0.4),
    (base_radius - wall_thickness, 0),
]
profile_pts = outer_pts + inner_pts

knob = (
    cq.Workplane("XZ")
    .polyline(profile_pts)
    .close()
    .revolve()
)

# Chamfered leading edge via conical cut
cutter = (
    cq.Workplane("XZ")
    .polyline([(0, 0), (chamfer_size, 0), (0, chamfer_size)])
    .close()
    .revolve()
    .translate((0, overall_length, 0))
)
knob = knob.cut(cutter)

# Ribbed texture (negative ribs) – patterned cuts
mid_y = overall_length / 2.0
outer_radius_mid = base_radius + (tip_radius + wall_thickness - base_radius) * (mid_y / overall_length)
result = knob
for i in range(rib_count):
    angle = i * 360.0 / rib_count
    x_center = outer_radius_mid - rib_thickness * 0.6
    rib_cut = (
        cq.Workplane()
        .box(rib_thickness, rib_depth, rib_height)
        .translate((x_center, mid_y, 0))
        .rotate((0, 0, 0), (0, 1, 0), angle)
    )
    result = result.cut(rib_cut)

result = result
