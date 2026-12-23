import cadquery as cq

# Parameters
plate_radius = 40.0          # outer radius of the whole part
plate_thickness = 5.0        # thickness of the solid base before shelling
rib_width = 5.0              # radial width of the peripheral rib
rib_height = 4.0             # height of the rib above the base
shell_thickness = 2.0        # wall thickness after shelling the base
rib_fillet_radius = 2.0      # fillet on the rib outer edge
hole_diameter = 8.0
hole_offset_radius = 30.0
num_holes = 4

class CircularPlateWithPeripheralRib:
    def __init__(self):
        self.base_shell = None
        self.rib = None
        self.result = None

    def _create_base_and_shell(self):
        # Solid disc that will be turned into a thin‑walled shell
        solid_base = (
            cq.Workplane("XY")
            .circle(plate_radius)
            .extrude(plate_thickness)
        )
        # Shell inward to obtain a hollow part with uniform wall thickness
        self.base_shell = solid_base.shell(-shell_thickness)
        return self.base_shell

    def _create_peripheral_rib(self):
        # Ring profile extruded on top of the base
        inner_rib_radius = plate_radius - rib_width
        rib = (
            cq.Workplane("XY")
            .circle(plate_radius)
            .circle(inner_rib_radius)
            .extrude(rib_height, combine=False)
        )
        # Position rib flush with the top of the base shell
        rib = rib.translate((0, 0, plate_thickness))
        self.rib = rib
        return rib

    def _union_components(self):
        self.result = self.base_shell.union(self.rib)
        return self.result

    def _fillet_rib_edge(self):
        # Fillet the outer circular edge of the rib for safety
        self.result = self.result.faces(">Z").edges().fillet(rib_fillet_radius)
        return self.result

    def _add_mounting_holes(self):
        self.result = (
            self.result.faces(">Z")
            .workplane()
            .polarArray(radius=hole_offset_radius, count=num_holes, startAngle=0, angle=360)
            .hole(hole_diameter)
        )
        return self.result

    def build(self):
        self._create_base_and_shell()
        self._create_peripheral_rib()
        self._union_components()
        self._fillet_rib_edge()
        self._add_mounting_holes()
        return self.result

part = CircularPlateWithPeripheralRib()
result = part.build()
