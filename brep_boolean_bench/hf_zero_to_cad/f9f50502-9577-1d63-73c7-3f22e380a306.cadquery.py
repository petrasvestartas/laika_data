import cadquery as cq

# Dimensions (max 100 units)
bracket_length = 80.0
bracket_width = 50.0
bracket_thickness = 8.0
slot_width = 12.0
slot_height = 40.0
slot_chamfer = 1.5
hole_diameter = 5.0
hole_depth = 6.0
hole_spacing = 30.0
hole_offset_y = -10.0
rib_thickness = 3.0
rib_height = 20.0
gusset_thickness = 4.0
gusset_height = 30.0

# Base solid centered at origin
result = cq.Workplane("XY").box(bracket_length, bracket_width, bracket_thickness)

# Curved slot on +X face (YZ plane)
result = (
    result.faces(">X")
    .workplane(centerOption='CenterOfBoundBox')
    .moveTo(-slot_width/2, -slot_height/2)
    .lineTo(-slot_width/2, slot_height/2)
    .threePointArc((0, slot_height/2 + slot_width/2), (slot_width/2, slot_height/2))
    .lineTo(slot_width/2, -slot_height/2)
    .threePointArc((0, -slot_height/2 - slot_width/2), (-slot_width/2, -slot_height/2))
    .close()
    .cutBlind(-bracket_thickness)
)

# Chamfer on slot entrance edges (on +X face)
result = result.faces(">X").edges().chamfer(slot_chamfer)

# Blind holes for pins on +X face
result = (
    result.faces(">X")
    .workplane(centerOption='CenterOfBoundBox')
    .pushPoints([(-hole_spacing/2, hole_offset_y), (hole_spacing/2, hole_offset_y)])
    .circle(hole_diameter/2)
    .cutBlind(hole_depth)
)

# Side ribs on +Y and -Y faces using dedicated workplanes
rib1 = (
    cq.Workplane(cq.Plane.XZ(), origin=(0, bracket_width/2, 0))
    .rect(rib_thickness, rib_height)
    .extrude(bracket_length)
)
rib2 = (
    cq.Workplane(cq.Plane.XZ(), origin=(0, -bracket_width/2, 0))
    .rect(rib_thickness, rib_height)
    .extrude(bracket_length)
)
result = result.union(rib1).union(rib2)

# Triangular gusset on top (+Z) face for load support
gusset = (
    cq.Workplane("XY")
    .workplane(offset=bracket_thickness/2)
    .center(0, bracket_width/2 - gusset_thickness/2)
    .polyline([
        (0, 0),
        (gusset_height, 0),
        (0, gusset_height),
    ])
    .close()
    .extrude(gusset_thickness)
)
result = result.union(gusset)
