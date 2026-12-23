import cadquery as cq

plate_width = 80.0
plate_height = 60.0
plate_thickness = 8.0
leg_thickness = 8.0
rib_width = 6.0
rib_height = 4.0
rib_depth = 3.0
num_ribs = 5
chamfer_size = 1.0
hole_diameter = 5.0
hole_offset_y = 10.0

outer = cq.Workplane("XY").rect(plate_width, plate_height).extrude(plate_thickness)
inner_cut = (
    cq.Workplane("XY", origin=(0, leg_thickness/2, 0))
    .rect(plate_width - 2 * leg_thickness, plate_height - leg_thickness)
    .extrude(plate_thickness)
)
base = outer.cut(inner_cut)
base = base.edges("|Z").chamfer(chamfer_size)

interior_width = plate_width - 2 * leg_thickness
rib_spacing = (interior_width - rib_width) / (num_ribs - 1) if num_ribs > 1 else 0
start_x = -interior_width / 2 + rib_width / 2
ribbed = (
    base.faces("<Z")
    .workplane()
    .center(start_x, 0)
    .rarray(rib_spacing, 0, num_ribs, 1, center=False)
    .rect(rib_width, rib_height)
    .cutBlind(rib_depth)
)

holes = (
    ribbed.faces(">Z")
    .workplane()
    .pushPoints([
        (-plate_width/2 + leg_thickness/2, -plate_height/2 + hole_offset_y),
        ( plate_width/2 - leg_thickness/2, -plate_height/2 + hole_offset_y),
        (-plate_width/2 + leg_thickness/2,  plate_height/2 - hole_offset_y),
        ( plate_width/2 - leg_thickness/2,  plate_height/2 - hole_offset_y),
    ])
    .hole(hole_diameter)
)

result = holes