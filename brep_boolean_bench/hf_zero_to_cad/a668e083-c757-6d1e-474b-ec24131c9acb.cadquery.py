import cadquery as cq

rail_length = 100.0
rail_width = 30.0
rail_height = 20.0
lip_height = 5.0
lip_thickness = 8.0
wall_thickness = 3.0
pocket_width = rail_width - 2 * wall_thickness
pocket_depth = rail_height - wall_thickness - lip_height
pocket_fillet_radius = 0.2
hole_diameter = 5.0
hole_spacing = 60.0
chamfer_distance = 0.2

outer = cq.Workplane().box(rail_length, rail_width, rail_height)
lip = (
    cq.Workplane()
    .box(rail_length, lip_thickness, lip_height)
    .translate((0, rail_width / 2 - lip_thickness / 2, rail_height / 2 + lip_height / 2))
)
base = outer.union(lip)

rail_with_pocket = (
    base.faces(">Z")
    .workplane()
    .rect(rail_length - 2 * wall_thickness, pocket_width)
    .cutBlind(-pocket_depth)
)

rail_chamfered = (
    rail_with_pocket.edges("|X").chamfer(chamfer_distance)
    .edges("|Y").chamfer(chamfer_distance)
)

rail_fillet = rail_chamfered.edges("|Z").fillet(pocket_fillet_radius)

rail_holes = (
    rail_fillet.faces("<Y")
    .workplane()
    .rarray(hole_spacing / 3, 0, 4, 1)
    .hole(hole_diameter)
)

result = rail_holes
