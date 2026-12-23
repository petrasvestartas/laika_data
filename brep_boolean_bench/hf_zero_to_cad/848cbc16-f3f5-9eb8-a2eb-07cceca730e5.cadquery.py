import cadquery as cq

outer_diameter = 35.0
outer_radius = outer_diameter / 2.0
base_thickness = 6.0
hub_height = 8.0
wall_thickness = 3.0
fillet_radius = 1.0
set_screw_diameter = 6.0
set_screw_hole_depth = hub_height + 2.0
set_screw_count = 12
set_screw_radius_offset = outer_radius - wall_thickness - 4.0
recess_depth = 4.0
rib_height = 2.0
rib_thickness = 2.0
rib_spacing = 15.0

base = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(base_thickness + hub_height)
)

shelled = base.shell(-wall_thickness)

recessed = (
    shelled.faces(">Z")
    .workplane()
    .circle(outer_radius - wall_thickness - 1.0)
    .cutBlind(-recess_depth)
)

filleted = recessed.faces(">Z").edges().fillet(fillet_radius)

ribs = (
    filleted.faces("<Z")
    .workplane()
    .pushPoints([
        (-rib_spacing/2, -rib_spacing/2),
        (rib_spacing/2, -rib_spacing/2),
        (-rib_spacing/2, rib_spacing/2),
        (rib_spacing/2, rib_spacing/2),
    ])
    .rect(rib_thickness, rib_thickness)
    .extrude(-rib_height)
)

final = (
    ribs.faces(">Z")
    .workplane()
    .polarArray(set_screw_radius_offset, 0, 360, set_screw_count)
    .hole(set_screw_diameter, depth=set_screw_hole_depth)
)

result = final