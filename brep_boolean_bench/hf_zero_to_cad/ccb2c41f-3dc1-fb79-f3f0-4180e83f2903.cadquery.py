import cadquery as cq

inlet_radius = 12.0
outlet_width = 30.0
outlet_height = 20.0
connector_length = 80.0
section_count = 5
section_height = connector_length / section_count
coupling_fillet = 3.0
hole_diameter = 5.0
hole_spacing = 35.0

def interp(start, end, t):
    return start + (end - start) * t

result = cq.Workplane('XY').circle(inlet_radius)
prev_w = None
prev_h = None
for i in range(1, section_count + 1):
    t = i / section_count
    w = interp(0, outlet_width, t)
    h = interp(0, outlet_height, t)
    if i == 1:
        result = (
            result
            .workplane(offset=section_height)
            .rect(w, h)
            .loft(combine=True)
        )
    else:
        result = (
            result
            .faces('>Z')
            .workplane()
            .rect(prev_w, prev_h)
            .workplane(offset=section_height)
            .rect(w, h)
            .loft(combine=True)
        )
    prev_w, prev_h = w, h

result = result.faces('>Z').fillet(coupling_fillet)
for sign in ['>X', '<X']:
    result = (
        result
        .faces(sign)
        .workplane()
        .rarray(hole_spacing, 0, 2, 1)
        .hole(hole_diameter)
    )

rib_width = inlet_radius * 0.6
rib = (
    cq.Workplane('XY')
    .rect(rib_width, rib_width)
    .extrude(connector_length * 0.6)
    .translate((0, 0, connector_length * 0.2))
)
result = result.union(rib)
