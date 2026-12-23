import cadquery as cq

arm_length = 70.0
arm_width = 20.0
arm_thickness = 10.0
pivot_hole_dia = 10.0
counterbore_radius = 8.0
counterbore_depth = 6.0
mounting_fillet_radius = 3.0
mounting_hole_dia = 4.0
mounting_hole_spacing = 40.0
base_plate_length = 80.0
base_plate_width = 40.0
base_plate_thickness = 8.0
rib_height = 4.0
rib_width = 6.0
rib_spacing = 12.0
chamfer_size = 1.0
fillet_radius = 2.0

base_sketch = (
    cq.Sketch()
    .polygon([
        (-base_plate_length/2, -base_plate_width/2),
        (base_plate_length/2, -base_plate_width/2),
        (base_plate_length/2, base_plate_width/4),
        (base_plate_length/4, base_plate_width/2),
        (-base_plate_length/2, base_plate_width/2),
    ])
)

base_plate = (
    cq.Workplane('XY')
    .placeSketch(base_sketch)
    .extrude(base_plate_thickness)
    .edges('>Z')
    .fillet(mounting_fillet_radius)
)

ribs = (
    base_plate.faces('>Z')
    .workplane()
    .pushPoints([
        (-base_plate_length/2 + rib_spacing, 0),
        (0, 0),
        (base_plate_length/2 - rib_spacing, 0),
    ])
    .rect(rib_width, rib_height)
    .extrude(rib_height/2)
)

arm = (
    cq.Workplane('XZ')
    .rect(arm_thickness, arm_width)
    .extrude(arm_length)
    .translate((0, base_plate_width/2 - arm_thickness/2, base_plate_thickness/2))
)

arm = (
    arm.faces('>Y')
    .workplane(centerOption='CenterOfMass')
    .cskHole(pivot_hole_dia, counterbore_radius*2, counterbore_depth)
)

mount_holes = (
    ribs.faces('>Z')
    .workplane()
    .pushPoints([(-mounting_hole_spacing/2, 0), (mounting_hole_spacing/2, 0)])
    .hole(mounting_hole_dia)
)

result = (
    mount_holes
    .union(arm)
)
