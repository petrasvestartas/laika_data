import cadquery as cq

nut_height = 15.0
nut_radius = 12.0
flange_thickness = 4.0
flange_outer_radius = 25.0
fillet_radius = 1.0
hole_diameter = 5.0
cbore_diameter = 8.0
cbore_depth = 3.0
mount_hole_diameter = 3.0
mount_hole_count = 4
mount_hole_radius = flange_outer_radius - 2.0

result = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(nut_radius, 0)
    .lineTo(nut_radius, nut_height)
    .lineTo(flange_outer_radius, nut_height)
    .lineTo(flange_outer_radius, nut_height + flange_thickness)
    .lineTo(0, nut_height + flange_thickness)
    .close()
    .revolve()
    .faces(">Z").edges().fillet(fillet_radius)
    .faces(">Z").workplane()
    .cboreHole(hole_diameter, cbore_diameter, cbore_depth)
    .faces(">Z").workplane()
    .polarArray(mount_hole_radius, 0, 360, mount_hole_count)
    .hole(mount_hole_diameter)
)
