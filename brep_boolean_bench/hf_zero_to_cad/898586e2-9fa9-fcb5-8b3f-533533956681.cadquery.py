import cadquery as cq
import math

body_length = 70.0
outer_radius = 25.0
mount_radius = 12.0
mount_depth = 10.0
inlet_radius = 8.0
outlet_radius = 8.0
inlet_z = 30.0
outlet_z = 50.0
pin_diameter = 4.0
pin_length = 15.0
pin_count = 6
pin_radius = outer_radius - 5.0
wall_thickness = 2.0
chamfer_size = 1.0

profile = (
    cq.Workplane("XZ")
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, body_length - mount_depth)
    .lineTo(mount_radius, body_length - mount_depth)
    .lineTo(mount_radius, body_length)
    .lineTo(0, body_length)
    .close()
)

solid_body = profile.revolve()

inlet_cut = (
    cq.Workplane("XZ")
    .center(0, inlet_z)
    .cylinder(body_length, inlet_radius * 2)
)
outlet_cut = (
    cq.Workplane("XZ")
    .center(0, outlet_z)
    .cylinder(body_length, outlet_radius * 2)
)
solid_body = solid_body.cut(inlet_cut).cut(outlet_cut)

solid_body = (
    solid_body
    .faces(">Z")
    .workplane()
    .hole(mount_radius * 2, depth=mount_depth)
)

pins = (
    cq.Workplane("XY")
    .pushPoints([
        (pin_radius * math.cos(math.radians(i * 360.0 / pin_count)),
         pin_radius * math.sin(math.radians(i * 360.0 / pin_count)))
        for i in range(pin_count)
    ])
    .circle(pin_diameter / 2)
    .extrude(pin_length)
)

solid_body = solid_body.union(pins)

shelled = solid_body.shell(wall_thickness)

result = (
    shelled
    .edges()
    .chamfer(chamfer_size)
)
