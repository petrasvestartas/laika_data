import cadquery as cq

# Dimensions
duct_length = 80.0
flange_width = 50.0
web_thickness = 5.0
flange_thickness = 6.0
web_height = 30.0
wall_thickness = 2.0
ramp_height = 20.0
ramp_length = 30.0
relief_diameter = 12.0
relief_offset_y = 15.0
relief_depth = 15.0
chamfer_size = 1.0

# Outer H‑section solid (solid core)
outer = (
    cq.Workplane("XY")
    .box(duct_length, web_thickness, web_height + 2 * flange_thickness, centered=(True, True, True))
    .union(
        cq.Workplane("XY")
        .transformed(offset=(0, flange_width - web_thickness, 0))
        .box(duct_length, web_thickness, web_height + 2 * flange_thickness, centered=(True, True, True))
    )
    .union(
        cq.Workplane("XY")
        .transformed(offset=(0, flange_width / 2, web_height / 2 + flange_thickness / 2))
        .box(duct_length, flange_width, flange_thickness, centered=(True, True, True))
    )
    .union(
        cq.Workplane("XY")
        .transformed(offset=(0, flange_width / 2, -web_height / 2 - flange_thickness / 2))
        .box(duct_length, flange_width, flange_thickness, centered=(True, True, True))
    )
)

# Create thin‑walled duct by shelling
duct = outer.shell(-wall_thickness)

# Side feed ramp (cut)
# Ramp is a triangular prism extruded along X and positioned on the -Y side
ramp = (
    cq.Workplane("YZ")
    .moveTo(0, 0)
    .lineTo(0, ramp_height)
    .lineTo(ramp_length, 0)
    .close()
    .extrude(duct_length)
    .translate((-duct_length / 2, -flange_width / 2, 0))
)
duct = duct.cut(ramp)

# Pressure relief opening (cylindrical cut through top flange)
# Position relative to side of duct
top_z = web_height / 2 + flange_thickness / 2
relief_cylinder = (
    cq.Workplane("XY")
    .center(relief_offset_y, top_z)
    .circle(relief_diameter / 2)
    .extrude(-relief_depth)
)
duct = duct.cut(relief_cylinder)

# Small chamfer on exterior edges for safety
result = duct.edges("((>X) or (<X))").chamfer(chamfer_size)
