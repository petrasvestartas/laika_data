import cadquery as cq

# Parameters
bracket_width = 80.0
bracket_height = 60.0
bracket_thickness = 8.0
flange_length = 30.0
flange_thickness = 6.0
web_thickness = 4.0
web_offset_x = -20.0
rib_count = 4
rib_spacing = 10.0
rib_height = 20.0
rib_thickness = 2.0
rib_depth = web_thickness
bolt_clearance = 4.0
boss_diameter = 20.0
boss_height = 10.0
cbore_diameter = 32.0
cbore_depth = 5.0
chamfer_size = 1.0

# Base plate with chamfered outer edges for safety
base = cq.Workplane("XY").box(bracket_width, bracket_thickness, bracket_height)
base = base.edges().chamfer(chamfer_size)
# Rearward flange attached to back face of base
flange = (
    base
    .faces("<Y")
    .workplane()
    .rect(bracket_width, flange_length)
    .extrude(flange_thickness)
)
# Internal web attached to front face of base, offset in X
web = (
    base
    .faces(">Y")
    .workplane()
    .center(web_offset_x, 0)
    .rect(web_thickness, bracket_height)
    .extrude(-bracket_thickness)
)
# Ribs on interior face of the web (assumed <X direction)
ribs = (
    base
    .union(web)
    .faces("<X")
    .workplane()
    .center(0, 0)
    .rect(rib_height, rib_thickness)
    .rarray(rib_spacing, 0, rib_count, 1)
    .extrude(rib_depth)
)
# Counterbored boss on front face centre of base
boss = (
    base
    .faces(">Y")
    .workplane()
    .circle(boss_diameter / 2)
    .extrude(boss_height)
)
# Assemble all features
result = base.union(flange).union(web).union(ribs).union(boss)
# Counterbore hole through bracket and boss
result = result.faces(">Y").workplane().cboreHole(bolt_clearance, cbore_diameter, cbore_depth)
