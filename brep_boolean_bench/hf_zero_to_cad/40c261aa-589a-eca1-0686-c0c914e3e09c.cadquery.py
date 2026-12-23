import cadquery as cq
import math
BS = cq.selectors.BoxSelector
# Parameters
outer_dia = 80.0
inner_dia = 40.0
length = 90.0
wall_thickness = (outer_dia - inner_dia) / 2.0
top_fillet = 4.0
thread_pitch = 5.0
thread_length = 30.0
thread_major_dia = outer_dia - 2.0
thread_minor_dia = inner_dia + 2.0
mount_hole_dia = 5.0
# Derived radii
outer_radius = outer_dia / 2.0
inner_radius = inner_dia / 2.0
thread_major_radius = thread_major_dia / 2.0
thread_minor_radius = thread_minor_dia / 2.0
# Base sleeve profile (XZ plane) with a relief pocket near mid length
profile = (
    cq.Workplane("XZ")
    .moveTo(outer_radius, 0)
    .lineTo(outer_radius, length - thread_length - top_fillet)
    .lineTo(inner_radius, length - thread_length - top_fillet)
    .lineTo(inner_radius, length - thread_length)
    .lineTo(thread_minor_radius, length - thread_length)
    .lineTo(thread_minor_radius, length)
    .lineTo(0, length)
    .close()
)
# Revolve to create solid sleeve
sleeve = profile.revolve(axisStart=(0,0,0), axisEnd=(0,1,0))
# Top outer fillet
sleeve = sleeve.faces('>Z').edges().fillet(top_fillet)
# Thread cut using twisted extrusion of a triangular profile
turns = thread_length / thread_pitch
angle = 360 * turns
thread_cut = (
    cq.Workplane('XY')
    .center(thread_major_radius, 0)
    .polygon(3, thread_pitch)
    .twistExtrude(thread_length, angle)
)
# Cut the thread from sleeve
sleeve = sleeve.cut(thread_cut)
# Side mounting holes (four equally spaced around circumference at mid length)
mid_z = length / 2.0
hole_positions = []
for deg in [0, 90, 180, 270]:
    rad = outer_radius - wall_thickness/2.0
    x = rad * math.cos(math.radians(deg))
    y = rad * math.sin(math.radians(deg))
    hole_positions.append((x, y))
result = (
    sleeve
    .faces('>Z')
    .workplane()
    .pushPoints(hole_positions)
    .hole(mount_hole_dia)
)
