import cadquery as cq

# Parameters
outer_radius = 45.0  # max dimension 100
inner_radius = 30.0
height = 20.0
wall_thickness = outer_radius - inner_radius
groove_width = 15.0
groove_depth = 5.0
chamfer_dist = 1.0
hole_spacing = 25.0
hole_offset_radial = outer_radius - 5.0
bolt_diameter = 4.0
head_diameter = 7.0
head_height = 3.0

# Construct profile for revolve: sector with flat top
profile = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, 0)
    .lineTo(inner_radius, height)
    .lineTo(outer_radius, height)
    .lineTo(outer_radius, 0)
    .close()
)

# Revolve sector around Z axis (full 360)
solid = profile.revolve(360)

# Central radial groove (cut into inner face)
# Create a rectangular prism that will be cut radially
groove = (
    cq.Workplane("XZ")
    .center(0, height/2)
    .rect(groove_width, height*0.6)
    .extrude(-groove_depth)  # negative towards inner radius
)

solid = solid.cut(groove)

# Chamfer on top outer edge
solid = solid.edges("(>>Z) and (>>Y)").chamfer(chamfer_dist)

# Add two mounting holes on outer cylindrical surface, symmetric around XZ plane
hole_plane = solid.faces(">Z").workplane()
result = (
    hole_plane
    .pushPoints([(-hole_spacing/2, 0), (hole_spacing/2, 0)])
    .center(hole_offset_radial, 0)
    .cboreHole(bolt_diameter, head_diameter, head_height)
    .combineSolids(solid)
)
