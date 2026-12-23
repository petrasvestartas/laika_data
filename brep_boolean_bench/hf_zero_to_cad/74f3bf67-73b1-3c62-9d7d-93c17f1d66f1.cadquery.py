import cadquery as cq

outer_diameter = 80.0
tube_length = 100.0
spiral_pitch = 15.0
groove_width = 5.0
groove_depth = 2.0
wall_thickness = 3.0
chamfer_size = 1.0

solid_cylinder = cq.Workplane("XY").circle(outer_diameter/2).extrude(tube_length)

hollow = solid_cylinder.shell(-wall_thickness)

hollow_chamfered = hollow.edges(">Z").chamfer(chamfer_size)

helix_path = cq.Wire.makeHelix(pitch=spiral_pitch, height=tube_length, radius=outer_diameter/2 - groove_depth/2)

groove_cut = (
    cq.Workplane("XY")
    .center(outer_diameter/2 - groove_depth/2, 0)
    .rect(groove_width, groove_depth)
    .sweep(helix_path)
)

result = hollow_chamfered.cut(groove_cut)
