import cadquery as cq

plate_width = 80.0
plate_height = 60.0
plate_thickness = 8.0
rib_offset = 15.0
rib_width = 6.0
rib_height = 20.0
rib_thickness = 4.0
pocket_width = 30.0
pocket_height = 20.0
pocket_depth = 4.0
hole_diameter = 5.0
cbore_diameter = 8.0
cbore_depth = 3.0
hole_spacing = 40.0
boss_radius = 10.0
boss_height = 12.0
fillet_radius = 1.5

base = (
    cq.Workplane("XY")
    .moveTo(-plate_width/2, -plate_height/2)
    .lineTo(plate_width/2 - rib_offset, -plate_height/2)
    .lineTo(plate_width/2 - rib_offset, -plate_height/2 + rib_width)
    .lineTo(plate_width/2, -plate_height/2 + rib_width)
    .lineTo(plate_width/2, plate_height/2)
    .lineTo(-plate_width/2, plate_height/2)
    .close()
    .extrude(plate_thickness)
)

base = (
    base.faces(">Z").workplane()
    .center(0, 0)
    .rect(pocket_width, pocket_height, forConstruction=False)
    .cutBlind(pocket_depth)
)

base = (
    base.faces(">Z").workplane()
    .center(-hole_spacing/2, 0)
    .cboreHole(hole_diameter, cbore_diameter, cbore_depth)
    .center(hole_spacing, 0)
    .cboreHole(hole_diameter, cbore_diameter, cbore_depth)
)

base = (
    base.faces("<Z").workplane()
    .center(-plate_width/2 + rib_offset, 0)
    .rect(rib_width, rib_height, forConstruction=False)
    .extrude(-rib_thickness)
)

boss = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(boss_radius)
    .extrude(boss_height)
)

result = base.union(boss)

result = result.edges("|Z").fillet(fillet_radius)
