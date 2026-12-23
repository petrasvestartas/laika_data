import cadquery as cq
import math
outer_radius = 40.0
cap_height = 20.0
wall_thickness = 3.0
thread_diameter = 8.0
thread_pitch = 1.5
thread_turns = 5
chamfer_size = 0.5
mount_hole_diameter = 4.0
mount_hole_angle = 45.0
base_radius = math.sqrt(outer_radius**2 - (outer_radius - cap_height)**2)
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(0, cap_height)
    .radiusArc((base_radius, 0), outer_radius)
    .close()
)
solid = profile.revolve(360, (0, 0, 0), (0, 1, 0))
thin_shell = solid.shell(-wall_thickness)
thin_shell = thin_shell.edges().chamfer(chamfer_size)
thread_length = thread_turns * thread_pitch
thread_profile = (
    cq.Workplane("XZ")
    .moveTo(thread_diameter / 2, 0)
    .lineTo(thread_diameter / 2 + thread_pitch / 2, thread_pitch / 2)
    .lineTo(thread_diameter / 2, thread_pitch)
    .close()
)
thread = thread_profile.twistExtrude(thread_length, 360 * thread_turns)
thread = thread.translate((0, 0, -wall_thickness / 2))
inner_bore_radius = thread_diameter / 2 - 0.2
bore = cq.Workplane("XY").cylinder(thread_length + wall_thickness, inner_bore_radius)
result = thin_shell.cut(bore).union(thread)
angle_rad = math.radians(mount_hole_angle)
hole_center_x = (base_radius - wall_thickness / 2) * math.cos(angle_rad)
hole_center_y = (base_radius - wall_thickness / 2) * math.sin(angle_rad)
hole_center_z = cap_height / 2
hole = cq.Workplane("XY").cylinder(cap_height, mount_hole_diameter / 2).translate((hole_center_x, hole_center_y, hole_center_z))
result = result.cut(hole)
