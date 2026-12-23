import cadquery as cq

outer_diameter = 80
outer_radius = outer_diameter / 2
shell_thickness = 2
flange_width = 6
flange_height = 4
chamfer_distance = 1.5
vent_radius = 2
vent_spacing = 12
vent_rows = 3
vent_cols = 5
vent_depth = 1.5
top_plate_thickness = 2

profile = (
    cq.Workplane("XZ")
    .lineTo(outer_radius - flange_width, 0)
    .lineTo(outer_radius - flange_width, flange_height)
    .threePointArc((outer_radius, flange_height + flange_width), (outer_radius, 0))
    .close()
)

solid = profile.revolve()

hollow = solid.shell(-shell_thickness)

chamfered = hollow.faces(">Z").edges().chamfer(chamfer_distance)

plate_width = outer_diameter - 2 * flange_width

top_z = flange_height + flange_width

plate = (
    cq.Workplane("XY")
    .rect(plate_width, plate_width)
    .extrude(top_plate_thickness)
    .translate((0, 0, top_z))
)

plate_vented = (
    plate
    .faces(">Z")
    .workplane()
    .rarray(vent_spacing, vent_spacing, vent_rows, vent_cols)
    .circle(vent_radius)
    .cutBlind(-vent_depth)
)

result = chamfered.union(plate_vented)
