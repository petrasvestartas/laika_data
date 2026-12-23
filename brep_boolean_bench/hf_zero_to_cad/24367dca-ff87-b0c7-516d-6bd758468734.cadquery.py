import cadquery as cq

# Core pipe parameters
elbow_center_radius = 30.0
pipe_outer_dia = 20.0
pipe_wall_thk = 2.0
chamfer_size = 0.5

outer_radius = pipe_outer_dia/2.0
inner_radius = outer_radius - pipe_wall_thk

# Loft path (quarter‑circle centerline)
path = (
    cq.Workplane("XY")
    .moveTo(elbow_center_radius, 0)
    .threePointArc((0, 0), (0, elbow_center_radius))
    .val()
)

# Sweep outer and inner profiles
outer = (
    cq.Workplane("XZ")
    .center(elbow_center_radius, 0)
    .circle(outer_radius)
    .sweep(path)
)
inner = (
    cq.Workplane("XZ")
    .center(elbow_center_radius, 0)
    .circle(inner_radius)
    .sweep(path)
)
result = outer.cut(inner)

# Inlet flange dimensions and bolt pattern
flange_width = 45.0
flange_height = 35.0
flange_thk = 5.0
bolt_hole_dia = 4.0
bolt_spacing = 30.0

# Create flange on the inlet side (face normal +X)
flange = (
    result.faces(">X")
    .workplane(invert=True)
    .rect(flange_width, flange_height)
    .extrude(flange_thk)
)
result = result.union(flange)
# Drill two bolt holes through flange and pipe
bolt_points = [(-bolt_spacing/2, 0), (bolt_spacing/2, 0)]
result = (
    result.faces(">X")
    .workplane()
    .pushPoints(bolt_points)
    .hole(bolt_hole_dia)
)

# Top mounting tab on the +Z outward face
tab_width = 30.0
tab_depth = 10.0
tab_height = 4.0
result = (
    result.faces(">Z")
    .workplane()
    .rect(tab_width, tab_depth)
    .extrude(tab_height)
)

# Side pocket cut on the outer +Y face
pocket_width = 20.0
pocket_depth = 6.0
pocket_depth_cut = 8.0
result = (
    result.faces(">Y")
    .workplane(offset=-1.0)
    .rect(pocket_width, pocket_depth)
    .cutBlind(pocket_depth_cut)
)

# Chamfer on the outlet circular face (+Y direction)
result = result.faces(">Y").edges().chamfer(chamfer_size)
