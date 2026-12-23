import cadquery as cq

# Parameters
base_width = 60.0
base_depth = 40.0
base_thickness = 10.0
tab_length = 15.0
tab_height = 8.0
circular_boss_radius = 5.0
pocket_width = 30.0
pocket_depth = 20.0
pocket_height = 6.0
set_screw_diameter = 3.0
set_screw_head_diameter = 6.0
set_screw_head_height = 2.0
set_screw_boss_radius = 8.0
set_screw_boss_height = 8.0
mount_hole_diameter = 5.0
mount_hole_offset_x = 20.0
mount_hole_offset_y = 15.0
rib_thickness = 3.0
rib_width = 5.0
rib_height = 5.0
chamfer_len = 1.0

# Composite sketch: rectangle with a central circular boss (two closed profiles)
base_sketch = (
    cq.Sketch()
    .rect(base_width, base_depth)
    .circle(circular_boss_radius)
)

# Extrude the composite sketch; results in two solids that will be fused later
base = cq.Workplane("XY").placeSketch(base_sketch).extrude(base_thickness)

# Forward-facing tab for cable routing
tab = (
    cq.Workplane("XY")
    .rect(tab_length, tab_height)
    .translate((0, base_depth/2 + tab_height/2, base_thickness/2))
    .extrude(base_thickness)
)

# Combine base and tab
part = base.union(tab)

# Add four reinforcing ribs on top surface
rib_positions = [(-base_width/4, -base_depth/4), (base_width/4, -base_depth/4),
                (-base_width/4, base_depth/4), (base_width/4, base_depth/4)]
for x, y in rib_positions:
    rib = (
        cq.Workplane("XY")
        .rect(rib_thickness, rib_width)
        .translate((x, y, base_thickness + rib_height/2))
        .extrude(rib_height)
    )
    part = part.union(rib)

# Rectangular pocket centered on top surface
part = (
    part.faces(">Z")
    .workplane()
    .rect(pocket_width, pocket_depth)
    .cutBlind(-pocket_height)
)

# Set screw boss on underside center
part = (
    part.faces("<Z")
    .workplane()
    .circle(set_screw_boss_radius)
    .extrude(-set_screw_boss_height)
)

# Counterbore for set screw head
part = (
    part.faces("<Z")
    .workplane()
    .circle(set_screw_head_diameter/2)
    .extrude(-set_screw_head_height)
)

# Clearance hole for set screw shaft (through boss)
part = (
    part.faces("<Z")
    .workplane()
    .circle(set_screw_diameter/2)
    .cutBlind(-set_screw_boss_height)
)

# Four mounting holes on top surface (through all thickness)
part = (
    part.faces(">Z")
    .workplane()
    .pushPoints([
        (-mount_hole_offset_x, -mount_hole_offset_y),
        ( mount_hole_offset_x, -mount_hole_offset_y),
        (-mount_hole_offset_x,  mount_hole_offset_y),
        ( mount_hole_offset_x,  mount_hole_offset_y),
    ])
    .hole(mount_hole_diameter)
)

# Apply chamfer to vertical outer edges
result = part.edges("|Z").chamfer(chamfer_len)
