import cadquery as cq

# Parameters
body_diameter = 40.0
body_length = 70.0
cup_outer_diameter = 70.0
cup_inner_diameter = body_diameter - 2.0
cup_height = 20.0
worm_diameter = 30.0
worm_length = 30.0
thread_pitch = 5.0
thread_depth = 2.0
fillet_radius = 1.5
chamfer_distance = 1.0
mount_hole_diameter = 5.0
mount_hole_spacing = 45.0

# Main body cylinder with edge fillet for safety
body = cq.Workplane('XY').circle(body_diameter/2).extrude(body_length).fillet(fillet_radius)

# Gear cup (hollow cylinder) attached to +Z end of body with sufficient overlap for fusion
cup_outer = cq.Workplane('XY').circle(cup_outer_diameter/2).extrude(cup_height)
cup_inner = cq.Workplane('XY').circle(cup_inner_diameter/2).extrude(cup_height)
cup = cup_outer.cut(cup_inner).translate((0, 0, body_length - 5))
# Chamfer outer lip of cup (top circular edge)
cup = cup.faces(">Z").edges().chamfer(chamfer_distance)

# Worm shaft attached to -Z end of body
worm_shaft = cq.Workplane('XY').circle(worm_diameter/2).extrude(worm_length)

# Thread cut on worm shaft using helix sweep
helix = cq.Wire.makeHelix(pitch=thread_pitch, height=worm_length, radius=worm_diameter/2 + thread_depth/2)
thread_profile = cq.Workplane('XY').rect(thread_depth, thread_pitch*0.6)
thread_solid = thread_profile.sweep(helix, makeSolid=True, isFrenet=True)
worm = worm_shaft.cut(thread_solid)

# Combine body, cup, and worm
combined = body.union(cup).union(worm)

# Add mounting holes through cup wall at two symmetric positions
hole = cq.Workplane('XY').circle(mount_hole_diameter/2).extrude(cup_height).translate((0, 0, body_length + cup_height/2))
hole_pair = hole.translate((mount_hole_spacing/2, 0, 0)).union(hole.translate((-mount_hole_spacing/2, 0, 0)))
combined = combined.cut(hole_pair)

result = combined