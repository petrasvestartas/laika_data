import cadquery as cq

short_leg_length = 50.0
long_leg_length = 80.0
thickness = 10.0
fillet_radius = 1.0
chamfer_distance = 0.8
hole_diameter = 6.0
hole_depth = 15.0
mount_hole_diameter = 5.0
mount_hole_spacing = 20.0
rib_width = 8.0
rib_height = 4.0

AngleProfile = [
    (0,0),
    (short_leg_length,0),
    (short_leg_length, thickness),
    (thickness, thickness),
    (thickness, long_leg_length),
    (0, long_leg_length),
    (0,0)
]

result = cq.Workplane("XY").polyline(AngleProfile).close().extrude(thickness)

result = result.edges("|Z").chamfer(chamfer_distance)

result = result.edges().fillet(fillet_radius)

rib = (cq.Workplane("XY")
       .moveTo(thickness/2, thickness/2)
       .rect(rib_width, rib_height)
       .extrude(thickness))
result = result.union(rib)

result = (result.faces("<Z")
          .workplane(centerOption="CenterOfMass")
          .moveTo(short_leg_length/2, thickness/2)
          .circle(hole_diameter/2)
          .cutBlind(-hole_depth))

for x in [short_leg_length/4, 3*short_leg_length/4]:
    result = (result.faces("<Z")
              .workplane()
              .moveTo(x, thickness/2)
              .hole(mount_hole_diameter))

for y in [long_leg_length/4, 3*long_leg_length/4]:
    result = (result.faces("<Z")
              .workplane()
              .moveTo(thickness/2, y)
              .hole(mount_hole_diameter))

slot_width = 12.0
slot_depth = 8.0
result = (result.faces("<Z")
          .workplane()
          .moveTo(thickness/2, long_leg_length/2)
          .rect(slot_width, slot_depth)
          .cutBlind(-thickness))