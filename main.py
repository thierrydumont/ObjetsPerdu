from app.generator import generate_bracket
import cadquery as cq

# Générer l'objet
result = generate_bracket()

# Exporter pour test (STL)
cq.exporters.export(result, 'bracket_test.stl')

print("STL exporté sous bracket_test.stl")