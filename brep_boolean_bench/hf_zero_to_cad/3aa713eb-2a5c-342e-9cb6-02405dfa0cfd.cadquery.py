import cadquery as cq

plate_width = 80.0
plate_height = 60.0
plate_thickness = 5.0
panel_hole_rows = 5
panel_hole_cols = 6
panel_hole_spacing_x = 10.0
panel_hole_spacing_y = 10.0
panel_hole_diameter = 3.0
panel_offset_x = -20.0
panel_offset_y = 0.0
mount_hole_diameter = 6.0
mount_hole_clearance = 7.0
mount_cbore_diameter = 10.0
mount_cbore_depth = 2.0
mount_hole_spacing = 30.0
mount_hole_count = 3
tab_width = 20.0
tab_length = 30.0
tab_thickness = plate_thickness
tab_chamfer = 0.8
gusset_length = 30.0
gusset_height = 20.0

def build_bracket():
    bracket = cq.Workplane("front").box(plate_width, plate_thickness, plate_height)
    bracket = (
        bracket
        .faces(">Y")
        .workplane()
        .move(panel_offset_x, panel_offset_y)
        .rarray(
            panel_hole_spacing_x,
            panel_hole_spacing_y,
            panel_hole_cols,
            panel_hole_rows,
        )
        .circle(panel_hole_diameter / 2)
        .cutThruAll()
    )
    bracket = (
        bracket
        .faces("<Y")
        .workplane()
        .center(0, 0)
        .rarray(
            mount_hole_spacing,
            0,
            mount_hole_count,
            1,
        )
        .cboreHole(
            mount_hole_clearance,
            mount_cbore_diameter,
            mount_cbore_depth,
        )
    )
    bracket = (
        bracket
        .faces(">Y")
        .workplane(centerOption='CenterOfBoundBox')
        .move(-plate_width / 2 + tab_width / 2, plate_height / 2 - tab_length / 2)
        .rect(tab_width, tab_length)
        .extrude(tab_thickness)
        .edges("|Z")
        .chamfer(tab_chamfer)
    )
    bracket = (
        bracket
        .faces(">Y")
        .workplane()
        .move(-plate_width / 2, -plate_height / 2)
        .line(gusset_length, 0)
        .line(0, gusset_height)
        .close()
        .extrude(-plate_thickness)
    )
    return bracket

result = build_bracket()
