import cadquery as cq

cap_side = 70.0
cap_thickness = 12.0
corner_radius = 6.0
wall_thickness = 4.0
aperture_diameter = 20.0
rim_height = 3.0
rim_extra = 2.0
inner_lip_diameter = 30.0
inner_lip_height = 4.0
chamfer_distance = 0.8
mount_hole_diameter = 5.0
mount_hole_offset = 12.0

base = cq.Workplane("XY").rect(cap_side, cap_side, centered=True).extrude(cap_thickness)
base = base.edges("|Z").fillet(corner_radius)

rim_outer = cap_side + rim_extra * 2
rim = cq.Workplane("XY").rect(rim_outer, rim_outer, centered=True).extrude(rim_height)
rim = rim.edges("|Z").fillet(corner_radius + rim_extra)
result = base.union(rim)

inner_cyl = cq.Workplane("XY").circle(inner_lip_diameter / 2).extrude(inner_lip_height).translate((0, 0, cap_thickness - inner_lip_height))
result = result.cut(inner_cyl)

result = result.workplane().hole(aperture_diameter)

pts = [
    (mount_hole_offset, 0),
    (-mount_hole_offset, 0),
    (0, mount_hole_offset),
    (0, -mount_hole_offset)
]
result = result.workplane().pushPoints(pts).hole(mount_hole_diameter)

result = result.edges("|Z").chamfer(chamfer_distance)
