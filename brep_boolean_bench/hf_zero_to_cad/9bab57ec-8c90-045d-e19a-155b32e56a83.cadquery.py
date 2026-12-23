import cadquery as cq
cover_length = 80.0
cover_width = 60.0
cover_thickness = 12.0
wall_thickness = 2.0
vent_height = 30.0
vent_width = 12.0
fillet_radius = 0.3
mount_hole_dia = 3.0
mount_hole_spacing = 40.0
rib_height = 4.0
rib_width = 6.0
rib_length = 30.0
rib_spacing = 20.0
base = cq.Workplane('XY').rect(cover_length, cover_width).extrude(cover_thickness)
hollow = base.shell(-wall_thickness)
vented = hollow.faces('>Y').workplane().rect(vent_width, vent_height).cutBlind(-cover_thickness)
filleted = vented.edges().fillet(fillet_radius)
mount_pts = [(-mount_hole_spacing/2, 0), (mount_hole_spacing/2, 0)]
with_holes = filleted.faces('>Z').workplane().pushPoints(mount_pts).hole(mount_hole_dia)
rib_plane = with_holes.faces('>Z').workplane()
for i in range(-1, 2, 2):
    rib = rib_plane.center(i*rib_spacing, 0).rect(rib_width, rib_length).extrude(rib_height)
    with_holes = with_holes.union(rib)
result = with_holes