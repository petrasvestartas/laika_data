import cadquery as cq

# Parameters
outer_radius = 30.0
wall_thickness = 5.0
housing_length = 60.0
pocket_depth = 12.0
pocket_width = 20.0
pocket_height = 25.0
vent_diameter = 4.0
vent_spacing = 10.0
fillet_radius = 2.0

# Base outer cylinder
outer_cyl = cq.Workplane('XY').circle(outer_radius).extrude(housing_length)
# Shell to create inner cavity
shell = outer_cyl.shell(-wall_thickness)

# Create side pocket block positioned tangent to outer surface
pocket_block = (
    cq.Workplane('XZ')
    .rect(pocket_depth, pocket_height)
    .extrude(pocket_width)
    .translate((outer_radius, 0, housing_length/2))
    .rotate((0,0,0), (0,0,1), 90)
)
# Cut pocket from housing
with_pocket = shell.cut(pocket_block)

# Create vent holes pattern within pocket region
vent_hole = cq.Workplane('XY').circle(vent_diameter/2).extrude(pocket_width+2)
vent_array = vent_hole.translate((outer_radius - pocket_depth/2, 0, housing_length/2))

# Pattern vents in grid within pocket
vent_pattern = vent_array
rows = int(pocket_height/vent_spacing)
cols = int(pocket_depth/vent_spacing)
for i in range(1, rows):
    for j in range(1, cols):
        offset = cq.Location(( - (pocket_depth/2) + j*vent_spacing, 0, - (pocket_height/2) + i*vent_spacing))
        vent_pattern = vent_pattern.union(vent_hole.move(offset))

# Cut vents from pocket
final = with_pocket.cut(vent_pattern)

# Add fillet on inner cylindrical surface (edges parallel to Z)
result = final.edges("|Z").fillet(fillet_radius)
