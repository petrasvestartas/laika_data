import cadquery as cq

# Primary dimensions (max 100 units)
base_width = 80.0
base_depth = 60.0
base_thickness = 5.0
frame_height = 12.0
frame_thickness = 6.0
dovetail_extension = 4.0  # horizontal overhang beyond side thickness
chamfer_size = 0.5
hole_diameter = 4.0
hole_spacing = 18.0
number_of_holes = 5

# Helper to build a single side dovetail profile and extrude it
def make_side_frame():
    # Sketch on XZ plane (Y is extrusion direction)
    side = (
        cq.Workplane("XZ")
        .moveTo(0, 0)
        .lineTo(frame_thickness, 0)
        .lineTo(frame_thickness + dovetail_extension, frame_height)
        .lineTo(dovetail_extension, frame_height)
        .close()
    )
    # Extrude through the entire depth of the base
    solid = side.extrude(base_depth)
    return solid

# Base plate
base = (
    cq.Workplane("XY")
    .box(base_width, base_depth, base_thickness, centered=(True, True, False))
)

# Left side frame (positioned at left edge of base)
left_frame = (
    make_side_frame()
    .translate((-base_width/2 + frame_thickness/2, 0, base_thickness))
)

# Right side frame (mirrored)
right_frame = (
    make_side_frame()
    .mirror(mirrorPlane="YZ")
    .translate((base_width/2 - frame_thickness/2, 0, base_thickness))
)

# Front and back short strips to close the perimeter (optional for completeness)
front_strip = (
    cq.Workplane("XY")
    .box(base_width - 2*frame_thickness, frame_thickness, frame_height, centered=(True, True, False))
    .translate((0, base_depth/2 - frame_thickness/2, base_thickness))
)
back_strip = (
    cq.Workplane("XY")
    .box(base_width - 2*frame_thickness, frame_thickness, frame_height, centered=(True, True, False))
    .translate((0, -base_depth/2 + frame_thickness/2, base_thickness))
)

# Assemble full part
result = (
    base.union(left_frame)
        .union(right_frame)
        .union(front_strip)
        .union(back_strip)
)

# Add chamfer to top outer edges of the frame
result = (
    result.edges(">Z and |X or >Z and |Y")
          .chamfer(chamfer_size)
)

# Create tapped holes across the top surface
hole_positions = []
start_x = -((number_of_holes-1) * hole_spacing) / 2.0
for i in range(number_of_holes):
    hole_positions.append((start_x + i*hole_spacing, 0))

result = (
    result.faces(">Z")
          .workplane(offset=0.01)  # tiny offset to ensure we are on the top face
          .pushPoints(hole_positions)
          .hole(hole_diameter)
)
