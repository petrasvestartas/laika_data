import cadquery as cq
import math

num_teeth = 50
module = 2.0
pressure_angle_deg = 20.0
gear_thickness = 15.0
bore_diameter = 20.0
addendum = module
dedendum = 1.25 * module

pitch_radius = module * num_teeth / 2.0
outer_radius = pitch_radius + addendum
root_radius = pitch_radius - dedendum
circular_pitch = math.pi * module
half_tooth_angle = (circular_pitch / (2.0 * pitch_radius))

base = cq.Workplane('XY').circle(root_radius).extrude(gear_thickness)
base = base.cut(cq.Workplane('XY').circle(bore_diameter/2.0).extrude(gear_thickness))

pts = [
    (root_radius * math.cos(-half_tooth_angle), root_radius * math.sin(-half_tooth_angle)),
    (outer_radius * math.cos(-half_tooth_angle), outer_radius * math.sin(-half_tooth_angle)),
    (outer_radius * math.cos(half_tooth_angle), outer_radius * math.sin(half_tooth_angle)),
    (root_radius * math.cos(half_tooth_angle), root_radius * math.sin(half_tooth_angle)),
]

tooth = (cq.Workplane('XY')
         .polyline(pts)
         .close()
         .extrude(gear_thickness))

teeth_union = cq.Workplane('XY')
angle_step = 360.0/num_teeth
for i in range(num_teeth):
    ang = i * angle_step
    rotated = tooth.rotate((0,0,0), (0,0,1), ang)
    teeth_union = teeth_union.union(rotated)

gear = base.union(teeth_union)

num_rows = 6
num_cols = 6
margin = root_radius + 2.0
grid_radius = outer_radius - 5.0
row_spacing = (grid_radius - margin) / (num_rows - 1)
col_spacing = (grid_radius - margin) / (num_cols - 1)

for r in range(num_rows):
    for c in range(num_cols):
        x = -grid_radius/2 + c * col_spacing
        y = -grid_radius/2 + r * row_spacing
        if x*x + y*y < (grid_radius-2)*(grid_radius-2):
            gear = gear.faces('>Z').workplane().pushPoints([(x, y)]).hole(3.0)

result = gear