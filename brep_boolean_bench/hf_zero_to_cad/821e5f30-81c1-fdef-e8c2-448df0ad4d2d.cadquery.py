import cadquery as cq

cap_outer_radius = 40.0
cap_wall_thickness = 2.0
cap_height = 15.0
inner_rim_thickness = 0.5
inner_rim_height = 2.0
rib_count = 12
rib_width = 5.0
rib_thickness = 2.0
rib_overlap = 0.2
chamfer_size = 0.5

inner_radius = cap_outer_radius - cap_wall_thickness

base_cap = cq.Workplane('XY').circle(cap_outer_radius).circle(inner_radius).extrude(cap_height)
inner_rim = (cq.Workplane('XY')
            .circle(inner_radius + inner_rim_thickness).circle(inner_radius)
            .extrude(inner_rim_height)
            .translate((0, 0, cap_height - inner_rim_height)))

rib_center_offset = cap_outer_radius + rib_thickness/2 - rib_overlap
rib_base = (cq.Workplane('XY')
            .center(rib_center_offset, 0)
            .rect(rib_width, cap_height)
            .extrude(rib_thickness))

ribs = rib_base
for i in range(1, rib_count):
    angle = i * 360.0 / rib_count
    ribs = ribs.union(rib_base.rotate((0, 0, 0), (0, 0, 1), angle))

result = base_cap.union(inner_rim).union(ribs).edges('|Z').chamfer(chamfer_size)
