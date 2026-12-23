import cadquery as cq

bracket_length = 80.0
bracket_width = 40.0
bracket_thickness = 6.0
slot_width = 4.0
slot_length = bracket_width - 8.0
slot_depth = 2.0
central_boss_radius = 8.0
central_boss_height = 8.0
chamfer_distance = 0.5
mount_hole_diameter = 5.0
mount_hole_clearance = 1.0
mount_cbore_diameter = mount_hole_diameter + 2 * mount_hole_clearance
mount_cbore_depth = 1.5
mount_spacing_x = bracket_length - 20.0
mount_spacing_y = bracket_width - 20.0
gusset_thickness = 2.0

top_offset = bracket_thickness / 2

base = cq.Workplane("XY").box(bracket_length, bracket_width, bracket_thickness)

with_slots = (
    base
    .faces(">X").workplane().rect(slot_width, slot_length).cutBlind(-slot_depth)
    .faces("<X").workplane().rect(slot_width, slot_length).cutBlind(-slot_depth)
    .faces(">Y").workplane().rect(slot_width, slot_length).cutBlind(-slot_depth)
    .faces("<Y").workplane().rect(slot_width, slot_length).cutBlind(-slot_depth)
)

boss = (
    with_slots
    .faces(">Y").workplane()
    .moveTo(central_boss_radius, 0)
    .line(0, central_boss_height)
    .line(-central_boss_radius, 0)
    .close()
    .revolve(360, (0, 0, 0), (0, 0, 1))
)

mount_points = [
    ( mount_spacing_x/2,  mount_spacing_y/2),
    (-mount_spacing_x/2,  mount_spacing_y/2),
    (-mount_spacing_x/2, -mount_spacing_y/2),
    ( mount_spacing_x/2, -mount_spacing_y/2),
]

with_mounts = (
    boss
    .workplane(offset=top_offset)
    .pushPoints(mount_points)
    .cboreHole(mount_hole_diameter, mount_cbore_diameter, mount_cbore_depth)
)

with_chamfer = with_mounts.edges("|Z").chamfer(chamfer_distance)

gusset_profile = [
    (-bracket_width/2, -bracket_thickness/2),
    ( bracket_width/2, -bracket_thickness/2),
    (0, bracket_thickness/2)
]

result = (
    with_chamfer
    .faces(">X").workplane()
    .polyline(gusset_profile)
    .close()
    .extrude(gusset_thickness)
)
