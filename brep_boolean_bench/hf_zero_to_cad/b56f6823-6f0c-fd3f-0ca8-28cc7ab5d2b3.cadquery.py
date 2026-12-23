import cadquery as cq

# Parameters
cap_diameter = 50.0
wall_thickness = 4.0
cap_height = 30.0
flange_diameter = 80.0
flange_thickness = 6.0
tap_hole_diameter = 4.0
tap_hole_offset = 15.0
inner_fillet_radius = 2.0
mount_hole_diameter = 5.0
mount_hole_spacing = 30.0
lug_length = 10.0
lug_width = 5.0
lug_thickness = 5.0

# Derived values
cap_radius = cap_diameter / 2.0
flange_radius = flange_diameter / 2.0
inner_radius = cap_radius - wall_thickness
total_height = cap_height + flange_thickness

# Outer profile (cylinder + flange) revolved about Y axis
outer_profile = (
    cq.Workplane("YZ")
    .lineTo(cap_radius, 0)
    .lineTo(cap_radius, cap_height)
    .lineTo(flange_radius, cap_height)
    .lineTo(flange_radius, total_height)
    .lineTo(0, total_height)
    .close()
)
outer_solid = outer_profile.revolve()

# Inner cavity profile (simple cylinder cut to height of cap)
inner_profile = (
    cq.Workplane("YZ")
    .lineTo(inner_radius, 0)
    .lineTo(inner_radius, cap_height)
    .lineTo(0, cap_height)
    .close()
)
inner_cavity = inner_profile.revolve()

# Create hollow part by subtracting cavity
hollow = outer_solid.cut(inner_cavity)

# Fillet inner and outer rim on top face (2 mm radius)
hollow = hollow.faces(">Z").edges().fillet(inner_fillet_radius)

# Tap hole through side wall into cavity
hollow = (
    hollow
    .workplane(offset=0)
    .center(tap_hole_offset, 0)
    .hole(tap_hole_diameter)
)

# Mounting holes on flange (three spaced points)
flange_face = hollow.faces(">Z")
flange_face = (
    flange_face.workplane()
    .pushPoints([
        (mount_hole_spacing/2, 0),
        (-mount_hole_spacing/2, 0),
        (0, mount_hole_spacing/2)
    ])
    .hole(mount_hole_diameter)
)

# External reinforcement lugs attached to side of the cap
lug1 = (
    cq.Workplane("XY")
    .rect(lug_length, lug_width)
    .extrude(lug_thickness)
    .translate((cap_radius, 0, cap_height/2))
)
lug2 = lug1.mirror(mirrorPlane="YZ")

result = hollow.union(lug1).union(lug2)
