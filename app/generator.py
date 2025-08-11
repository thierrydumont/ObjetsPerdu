import cadquery as cq
#from cadquery import show_object
from jupyter_cadquery import show, set_defaults
set_defaults(axes=True, grid=(1, 1, 1), ortho=True)
# Configuration du viewer
#
# Paramètres
bracket_width = 20
bracket_height = 40
bracket_thickness = 5
bracket_holes = 5 
#bracket_style

def generate_bracket(bracket_width, bracket_height, bracket_thickness):
    verticale = cq.Workplane("XY").box(bracket_thickness, bracket_width, bracket_height)
    verticale_hole = (
    cq.Workplane("ZY")
        .workplane(offset=-(bracket_thickness / 2))  # Positionne à l’arrière du bloc
        .center(0, 0)
        .circle(bracket_holes / 2)
        .extrude(bracket_thickness)  # Traverse juste l’épaisseur
    )
    verticale = verticale.cut(verticale_hole)

    horizontal = (
        cq.Workplane("XY")
        .transformed(offset=((bracket_height / 2) - (bracket_thickness/2), 0, -bracket_height / 2))
        .box(bracket_height, bracket_width, bracket_thickness)
    )
    horizontal_hole = (
    cq.Workplane("YX")
        .transformed(offset=(0, (bracket_height / 2), (bracket_height / 2)+(bracket_thickness/2)))
        .center(0, 0)
        .circle(bracket_holes / 2)
        .extrude(-bracket_thickness)  # Traverse juste l’épaisseur
    )
    horizontal = horizontal.cut(horizontal_hole)
    return verticale.union(horizontal)



# Génération et affichage
bracket = generate_bracket(bracket_width, bracket_height, bracket_thickness)
show(bracket)