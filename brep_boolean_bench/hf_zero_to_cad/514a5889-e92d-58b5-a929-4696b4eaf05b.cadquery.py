import cadquery as cq

# Parameters
outer_radius = 30.0
wall_thickness = 2.0
conduit_height = 20.0
corner_radius = 3.0
hole_diameter = 3.2
hole_positions = [conduit_height/4.0, conduit_height/2.0, 3*conduit_height/4.0]

inner_radius = outer_radius - wall_thickness
mid_radius = inner_radius + wall_thickness/2.0

result = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, 0)
    .lineTo(inner_radius, conduit_height)
    .lineTo(outer_radius - corner_radius, conduit_height)
    .threePointArc((outer_radius, conduit_height), (outer_radius, conduit_height - corner_radius))
    .lineTo(outer_radius, 0)
    .close()
    .revolve(360)
    # Drill three radially oriented holes equally spaced along height
    .transformed(offset=(mid_radius, 0, 0), rotate=(0, 90, 0))
    .workplane()
    .pushPoints([(0, z - conduit_height/2) for z in hole_positions])
    .hole(hole_diameter)
)
