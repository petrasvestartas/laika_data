import cadquery as cq

# parameters
cover_width = 80.0
cover_height = 60.0
cover_depth = 8.0
shell_thickness = 1.5
shoulder_width = 30.0
shoulder_height = 20.0
shoulder_offset = 5.0
grip_spacing_x = 12.0
grip_spacing_y = 12.0
grip_rib_width = 3.0
grip_depth = 0.8
chamfer_size = 0.5
hole_diameter = 4.0
hole_offset_x = 20.0
hole_offset_y = 15.0

# derived counts
grip_rib_count_x = int(cover_width / grip_spacing_x) + 1
grip_rib_count_y = int(cover_height / grip_spacing_y) + 1

# base plate
base_plate = cq.Workplane('XY').box(cover_width, cover_height, cover_depth)
# shoulder block
shoulder_block = (
    cq.Workplane('XY')
    .box(shoulder_width, shoulder_height, cover_depth)
    .translate((cover_width/2 - shoulder_width/2, -cover_height/2 + shoulder_offset + shoulder_height/2, 0))
)
combined = base_plate.union(shoulder_block)
# shell
shell = combined.shell(-shell_thickness)
# chamfer top outer edges
shell = shell.edges("|Z").chamfer(chamfer_size)
# mounting holes on front face (+Y)
shell = (
    shell.faces('>Y')
    .workplane()
    .pushPoints([(-hole_offset_x, hole_offset_y), (hole_offset_x, hole_offset_y)])
    .hole(hole_diameter)
)
# grip ribs on top face (+Z)
vertical_ribs = (
    shell.faces('>Z')
    .workplane()
    .rarray(grip_spacing_x, 0, grip_rib_count_x, 1)
    .rect(grip_rib_width, cover_height)
    .extrude(grip_depth)
)
horizontal_ribs = (
    shell.faces('>Z')
    .workplane()
    .rarray(0, grip_spacing_y, 1, grip_rib_count_y)
    .rect(cover_width, grip_rib_width)
    .extrude(grip_depth)
)
grip = vertical_ribs.union(horizontal_ribs)
result = shell.union(grip)
