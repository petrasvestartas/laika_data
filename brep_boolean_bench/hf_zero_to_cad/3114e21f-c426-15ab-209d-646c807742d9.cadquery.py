import cadquery as cq
import math

# Parameters
outer_diameter = 80.0
hub_diameter = 40.0
flange_thickness = 8.0
hub_thickness = 5.0
num_bolts = 6
bolt_hole_diameter = 5.0
counterbore_diameter = 8.0
counterbore_depth = 4.0
bolt_circle_radius = 30.0
rib_width = 6.0
rib_height = 4.0
rib_thickness = 2.0
chamfer_size = 1.0

# Base hub
hub = cq.Workplane('XY').circle(hub_diameter/2).extrude(hub_thickness)
# Flange (rear side)
flange = (
    cq.Workplane('XY')
    .circle(outer_diameter/2)
    .extrude(flange_thickness)
    .translate((0, 0, -flange_thickness))
)
# Combine hub and flange
part = hub.union(flange)
# Add interior rib attached to hub outer edge on front side
rib_offset = hub_diameter/2 - rib_width/2
rib = (
    cq.Workplane('XY')
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
    .translate((rib_offset, 0, hub_thickness - rib_height))
)
part = part.union(rib)
# Counterbore holes pattern on rear face
hole_locations = []
for i in range(num_bolts):
    angle = i * 360.0 / num_bolts
    x = bolt_circle_radius * math.cos(math.radians(angle))
    y = bolt_circle_radius * math.sin(math.radians(angle))
    hole_locations.append((x, y))
rear_wp = part.faces('<Z').workplane()
rear_wp = rear_wp.pushPoints(hole_locations)
rear_wp = rear_wp.circle(counterbore_diameter/2).cutBlind(counterbore_depth)
rear_wp = rear_wp.circle(bolt_hole_diameter/2).cutBlind(hub_thickness + flange_thickness)
part = rear_wp
# Chamfer outer edge of flange rear face
part = part.faces('<Z').edges().chamfer(chamfer_size, chamfer_size)

result = part