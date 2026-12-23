import cadquery as cq

# Simple test fillet on a union of two cylinders
c1 = cq.Workplane('YZ').circle(20).extrude(80)
c2 = cq.Workplane('XZ').circle(15).extrude(50).translate((40,0,0))
union = c1.union(c2)
result = union.fillet(2)
