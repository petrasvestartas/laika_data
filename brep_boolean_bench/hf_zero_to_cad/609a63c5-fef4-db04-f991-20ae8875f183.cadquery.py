import cadquery as cq
# Parameters
height = 70
outer_diameter_bottom = 40
outer_diameter_top = 60
wall_thickness_bottom = 8
wall_thickness_top = 5
port_diameter = 16
port_center_z = height * 0.5
mount_hole_diameter = 6
counterbore_diameter = 12
counterbore_depth = 10
chamfer_size = 1
rib_height = 10
rib_thickness = 2
rib_width = 4
rib_count = 4
outer_radius = outer_diameter_bottom/2
inner_radius = outer_radius - wall_thickness_bottom
# Valve body profile
profile = (cq.Workplane('XZ')
    .polyline([
        (outer_diameter_bottom/2, 0),
        (outer_diameter_top/2, height),
        (outer_diameter_top/2 - wall_thickness_top, height),
        (outer_diameter_bottom/2 - wall_thickness_bottom, 0),
        (outer_diameter_bottom/2, 0)
    ])
    .close()
)
valve_body = profile.revolve()
# Side port cut
port = (cq.Workplane('YZ')
    .center(0, port_center_z)
    .circle(port_diameter/2)
    .extrude(outer_diameter_top)
)
valve_body = valve_body.cut(port)
# Counterbored mounting hole
mount_radius = outer_radius - wall_thickness_bottom/2
mount_z = height * 0.3
through_hole = (cq.Workplane('YZ')
    .center(mount_radius, mount_z)
    .circle(mount_hole_diameter/2)
    .extrude(outer_diameter_top)
)
counterbore = (cq.Workplane('YZ')
    .center(mount_radius, mount_z)
    .circle(counterbore_diameter/2)
    .extrude(counterbore_depth)
)
valve_body = valve_body.cut(through_hole).cut(counterbore)
# Stiffening ribs extending through wall
rib_center_radius = outer_radius - wall_thickness_bottom/2
rib = (cq.Workplane('YZ')
    .center(rib_center_radius, height/2)
    .rect(rib_thickness, rib_height)
    .extrude(rib_width)
    .translate((inner_radius, 0, 0))
)
# Replicate ribs around circumference
ribs = rib
for i in range(1, rib_count):
    ribs = ribs.union(rib.rotate((0,0,0), (0,0,1), i*360/rib_count))
valve_body = valve_body.union(ribs)
# Chamfer outer vertical edges
valve_body = valve_body.edges('>Z').chamfer(chamfer_size)
result = valve_body