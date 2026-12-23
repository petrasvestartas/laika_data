import cadquery as cq

# Parameters
arc_radius = 30.0
square_side = 12.0
wall_thickness = 1.5
chamfer_size = 0.5
base_width = 30.0
base_length = 40.0
base_thickness = 6.0
vent_hole_diameter = 3.0
vent_hole_spacing = 6.0
vent_hole_rows = 3
vent_hole_columns = 4
mount_hole_diameter = 5.0
mount_hole_spacing = 20.0
mount_hole_rows = 2
mount_hole_columns = 2

# Square profile sketch for sweep
profile = cq.Sketch().rect(square_side, square_side)
# Path: three‑point arc in XZ plane
path = (
    cq.Workplane('XZ')
    .moveTo(0, 0)
    .threePointArc((arc_radius * 0.5, arc_radius * 0.6), (arc_radius, 0))
    .wire()
)
# Sweep outer shape
outer = (
    cq.Workplane('XY')
    .add(profile)
    .sweep(path, multisection=False)
)
# Hollow to create wall thickness
handle = outer.shell(-wall_thickness)
# Chamfer start and end faces
handle = (
    handle.faces("<X")
    .edges()
    .chamfer(chamfer_size)
    .faces(">X")
    .edges()
    .chamfer(chamfer_size)
)
# Vent holes on the side (+Y face)
handle = (
    handle.faces('>Y')
    .workplane()
    .rarray(vent_hole_spacing, vent_hole_spacing, vent_hole_columns, vent_hole_rows, center=True)
    .hole(vent_hole_diameter)
)
# Base plate attached to start face
base = (
    cq.Workplane('YZ')
    .rect(base_length, base_width)
    .extrude(base_thickness)
    .translate((-base_thickness, 0, 0))
)
# Mounting holes on base
base = (
    base.faces('>X')
    .workplane()
    .rarray(mount_hole_spacing, mount_hole_spacing, mount_hole_columns, mount_hole_rows, center=True)
    .hole(mount_hole_diameter)
)
# Combine handle with base
result = handle.union(base)
