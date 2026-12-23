import cadquery as cq
import math

# parameters
disc_radius = 40.0
_disc_thickness = 8.0
pillar_radius = 8.0
pillar_height = 20.0
edge_profile_height = 3.0
inner_offset = 2.0
outer_offset = 3.0
chamfer_distance = 0.5
hole_diameter = 4.0
hole_count = 6
hole_radius_from_center = disc_radius - 5.0

# spline control points relative to profile origin (X,Z)
spline_pts = [
    (disc_radius - inner_offset + 1, edge_profile_height * 0.6),
    (disc_radius + outer_offset - 1, edge_profile_height * 0.3)
]

class DiscWithPillar:
    def __init__(self):
        self.wp = cq.Workplane('XY')

    def _base_disc(self):
        return self.wp.circle(disc_radius).extrude(_disc_thickness)

    def _edge_decoration(self):
        inner_r = disc_radius - inner_offset
        outer_r = disc_radius + outer_offset
        profile = (
            cq.Workplane('XZ')
            .moveTo(inner_r, 0)
            .lineTo(inner_r, edge_profile_height)
            .spline(spline_pts)
            .lineTo(outer_r, edge_profile_height / 2)
            .lineTo(outer_r, 0)
            .close()
        )
        return profile.revolve()

    def _central_pillar(self):
        return (
            cq.Workplane('XY')
            .circle(pillar_radius)
            .extrude(pillar_height)
        )

    def _mounting_holes(self, solid):
        pts = []
        for i in range(hole_count):
            angle = 2 * math.pi * i / hole_count
            x = hole_radius_from_center * math.cos(angle)
            y = hole_radius_from_center * math.sin(angle)
            pts.append((x, y))
        return (
            solid.faces('>Z')
            .workplane()
            .pushPoints(pts)
            .hole(hole_diameter)
        )

    def build(self):
        disc = self._base_disc()
        decoration = self._edge_decoration().translate((0, 0, _disc_thickness))
        disc_with_dec = disc.union(decoration)
        pillar = self._central_pillar().translate((0, 0, _disc_thickness))
        assembled = disc_with_dec.union(pillar)
        assembled = assembled.faces('>Z').chamfer(chamfer_distance)
        final = self._mounting_holes(assembled)
        return final

result = DiscWithPillar().build()
