import cadquery as cq
m_leg=80; m_vert=60; th=10
horiz=cq.Workplane('XY').box(m_leg,th,th).translate((m_leg/2,0,0))
vert=cq.Workplane('XY').box(th,m_vert,th).translate((0,m_vert/2,0))
base=horiz.union(vert)
result=base.edges('not(>X or >Y) and |Z').fillet(2)
