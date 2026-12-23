import cadquery as cq

guide_length = 70.0
guide_width = 40.0
guide_height = 20.0
slot_width = 12.0
slot_depth = 8.0
pilot_hole_dia = 4.0
side_fillet_radius = 2.0
mount_hole_dia = 5.0
mount_hole_offset = 6.0
rib_height = 4.0
rib_thickness = 6.0
rib_length = 30.0

base = cq.Workplane('XY').box(guide_length, guide_width, guide_height, centered=(True, True, False))

slot_profile = (
    cq.Workplane('YZ', origin=(0, guide_width/2, guide_height/2))
    .moveTo(-slot_depth/2, -guide_height/2)
    .lineTo(-slot_depth/2, guide_height/2)
    .lineTo(slot_depth/2, guide_height/2)
    .lineTo(slot_depth/2, -guide_height/2)
    .close()
)
slot = slot_profile.extrude(slot_width)
base = base.cut(slot)

base = (
    base
    .faces('>Y')
    .workplane()
    .center(0, guide_height - 4.0)
    .hole(pilot_hole_dia)
)

base = base.edges('<Y and |Z').fillet(side_fillet_radius)

px = guide_length/2 - mount_hole_offset
py = guide_width/2 - mount_hole_offset
base = (
    base
    .faces('<Z')
    .workplane()
    .pushPoints([
        ( px,  py),
        (-px,  py),
        (-px, -py),
        ( px, -py)
    ])
    .hole(mount_hole_dia)
)

rib = (
    cq.Workplane('XY')
    .workplane(offset=guide_height)
    .center(0, 0)
    .rect(rib_length, rib_thickness)
    .extrude(rib_height)
)
result = base.union(rib)
