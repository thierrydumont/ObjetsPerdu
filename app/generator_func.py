import cadquery as cq

def generate_bracket(width, height, thickness, hole_diam):
    verticale = cq.Workplane("XY").box(thickness, width, height)
    verticale_hole = (
        cq.Workplane("ZY")
        .workplane(offset=-(thickness / 2))
        .center(0, 0)
        .circle(hole_diam / 2)
        .extrude(thickness)
    )
    verticale = verticale.cut(verticale_hole)
    horizontal = (
        cq.Workplane("XY")
        .transformed(offset=((height / 2) - (thickness / 2), 0, -height / 2))
        .box(height, width, thickness)
    )
    horizontal_hole = (
        cq.Workplane("YX")
        .transformed(offset=(0, (height / 2), (height / 2) + (thickness / 2)))
        .center(0, 0)
        .circle(hole_diam / 2)
        .extrude(-thickness)
    )
    horizontal = horizontal.cut(horizontal_hole)
    return verticale.union(horizontal)