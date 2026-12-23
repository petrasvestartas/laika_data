import cadquery as cq

bracket_length = 70
bracket_width = 30
bracket_thickness = 8
mount_hole_diameter = 5
mount_hole_spacing = 50
clearance_hole_diameter = 8
clearance_fillet_radius = 1.0
rib_height = 4
rib_width = 8
rib_length = bracket_length - 20
edge_fillet_radius = 0.8

base = (
    cq.Workplane('XY')
    .rect(bracket_length, bracket_width)
    .extrude(bracket_thickness)
)

mount_faces = base.faces('>Z')
mount_workplane = mount_faces.workplane()
mount_workplane = (
    mount_workplane
    .pushPoints([(-mount_hole_spacing / 2, bracket_width / 2 - 5),
                (mount_hole_spacing / 2, bracket_width / 2 - 5)])
    .hole(mount_hole_diameter)
)

clearance_workplane = base.faces('>Z').workplane()
clearance_workplane = clearance_workplane.center(0, 0).hole(clearance_hole_diameter)

# Fillet clearance hole edge
clearance_fillet = base.edges('|Z').fillet(clearance_fillet_radius)

# Add rib on opposite face
rib = (
    clearance_fillet.faces('<Z')
    .workplane()
    .center(0, 0)
    .rect(rib_length, rib_width)
    .extrude(rib_height)
)

# Global edge fillet for safety
result = rib.edges('|Z').fillet(edge_fillet_radius)
