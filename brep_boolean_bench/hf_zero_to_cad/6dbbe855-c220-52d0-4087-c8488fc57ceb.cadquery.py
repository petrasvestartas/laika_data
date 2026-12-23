import cadquery as cq

# Parameters
bracket_width = 60.0
bracket_height = 40.0
bracket_thickness = 5.0
rib_thickness = 2.0
rim_width = 4.0
internal_rib_thickness = 2.0
hole_clearance = 10.0
chamfer_depth = 0.8
csk_angle = 45.0
csk_extra = 2 * chamfer_depth

tab_length = 12.0
tab_width = 6.0
tab_thickness = 3.0
intersect_offset = 0.5

# Base plate
base = (
    cq.Workplane("XY")
    .rect(bracket_width, bracket_height)
    .extrude(bracket_thickness)
)

# Peripheral rib skirt (raised flange) intersecting base
rib_z = bracket_thickness - intersect_offset
outer_rib = (
    cq.Workplane("XY")
    .rect(bracket_width + 2 * rim_width, bracket_height + 2 * rim_width)
    .extrude(rib_thickness)
    .translate((0, 0, rib_z))
)
inner_cut = (
    cq.Workplane("XY")
    .rect(bracket_width, bracket_height)
    .extrude(rib_thickness + 0.01)
    .translate((0, 0, rib_z))
)
rib_skirt = outer_rib.cut(inner_cut)

# Central internal rib across width intersecting rib skirt
internal_rib_z = bracket_thickness + rib_thickness - intersect_offset
internal_rib_width = bracket_width - 2 * rim_width
internal_rib = (
    cq.Workplane("XY")
    .rect(internal_rib_width, internal_rib_thickness)
    .extrude(rib_thickness)
    .translate((0, 0, internal_rib_z))
)

# Side mounting tab on right side intersecting rib skirt
tab_z = bracket_thickness + rib_thickness - intersect_offset
tab = (
    cq.Workplane("XY")
    .rect(tab_length, tab_width)
    .extrude(tab_thickness)
    .translate((bracket_width / 2 + tab_length / 2, 0, tab_z))
)

# Fuse all components into a single solid using a single union call
result = base.union(rib_skirt, internal_rib, tab)

# Clearance hole with chamfer (countersink style)
result = (
    result
    .faces(">Z")
    .workplane()
    .hole(hole_clearance)
    .faces(">Z")
    .workplane()
    .cskHole(diameter=hole_clearance, depth=chamfer_depth,
             cskDiameter=hole_clearance + csk_extra, cskAngle=csk_angle)
)
