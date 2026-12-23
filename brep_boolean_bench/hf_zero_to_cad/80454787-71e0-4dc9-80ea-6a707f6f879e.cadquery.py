import cadquery as cq

# Parameters
outer_width = 80.0
outer_depth = 60.0
outer_height = 30.0
shell_thickness = 2.0
rim_chamfer = 0.5
guide_rib_width = 6.0
guide_rib_height = 20.0
mount_hole_diameter = 5.0
mount_hole_spacing = 30.0
mount_hole_offset = 10.0
slot_width = 8.0
slot_length = 20.0
slot_offset = 15.0

class GantryFrame:
    def __init__(self):
        pass
    def model(self):
        base = (
            cq.Workplane("XY")
            .rect(outer_width, outer_depth)
            .extrude(outer_height)
        )
        shell = base.shell(-shell_thickness)
        shell = (
            shell.edges("|Z")
            .chamfer(rim_chamfer)
        )
        # Mounting holes on outer top face
        top_holes = (
            shell.faces(">Z")
            .workplane()
            .center(mount_hole_offset, mount_hole_offset)
            .rarray(
                mount_hole_spacing,
                mount_hole_spacing,
                int((outer_width - 2 * mount_hole_offset) / mount_hole_spacing) + 1,
                int((outer_depth - 2 * mount_hole_offset) / mount_hole_spacing) + 1,
            )
            .hole(mount_hole_diameter)
        )
        # Interior guide rib on +X side (inner wall)
        rib1 = (
            top_holes.faces(">X")
            .workplane(offset=-shell_thickness)
            .rect(guide_rib_width, guide_rib_height)
            .extrude(-guide_rib_width)
        )
        # Interior guide rib on -X side (inner wall)
        rib2 = (
            rib1.faces("<X")
            .workplane(offset=-shell_thickness)
            .rect(guide_rib_width, guide_rib_height)
            .extrude(guide_rib_width)
        )
        # Cable routing slot on outer top face
        final = (
            rib2.faces(">Z")
            .workplane()
            .center(0, slot_offset)
            .rect(slot_width, slot_length)
            .cutBlind(-shell_thickness)
        )
        return final

result = GantryFrame().model()
