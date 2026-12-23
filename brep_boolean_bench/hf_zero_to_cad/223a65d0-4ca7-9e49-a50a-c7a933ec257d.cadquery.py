import cadquery as cq

# Parameters
extrusion_width = 60.0
extrusion_height = 40.0
extrusion_length = 30.0
wall_thickness = 1.0
protrusion_width = 8.0
protrusion_height = 12.0
protrusion_offset_from_top = 10.0
rib_width = 4.0
rib_height = 18.0
chamfer_distance = 0.5
hole_diameter = 3.0
hole_spacing = 12.0
hole_count = 4
hole_offset_from_bottom = 8.0

profile_points = [
    (0, 0),
    (extrusion_width, 0),
    (extrusion_width, extrusion_height),
    (0, extrusion_height),
    (0, extrusion_height - protrusion_offset_from_top),
    (protrusion_width, extrusion_height - protrusion_offset_from_top),
    (protrusion_width, extrusion_height - protrusion_offset_from_top - protrusion_height),
    (0, extrusion_height - protrusion_offset_from_top - protrusion_height)
]

result = (
    cq.Workplane("XZ")
    .polyline(profile_points)
    .close()
    .extrude(extrusion_length)
    .edges()
    .chamfer(chamfer_distance)
    .shell(-wall_thickness)
    .faces("<X")
    .workplane()
    .rect(rib_width, rib_height)
    .extrude(extrusion_length, combine=True)
    .faces("<X")
    .workplane()
    .moveTo(wall_thickness + rib_width/2, hole_offset_from_bottom)
    .rarray(0, hole_spacing, 1, hole_count)
    .hole(hole_diameter)
)
