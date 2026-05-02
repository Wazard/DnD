from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

file_path = "rome_dnd_map_layout.pdf"

c = canvas.Canvas(file_path, pagesize=letter)
width, height = letter

# Draw grid
grid_size = 40
for x in range(0, int(width), grid_size):
    c.line(x, 0, x, height)
for y in range(0, int(height), grid_size):
    c.line(0, y, width, y)

# Add location labels
c.setFont("Helvetica", 10)

locations = {
    "TAVERN": (100, 500),
    "DOCKS": (80, 420),
    "WAREHOUSES": (160, 420),
    "MARKET": (250, 500),
    "SLUMS": (120, 300),
    "GOVERNMENT HILL": (350, 550),
    "CITY WALLS": (400, 450),
    "TRADE ROADS": (300, 250),
    "COASTAL CLIFFS": (80, 200),
    "SEA CAVES": (80, 120),
    "ABANDONED CHAPEL": (220, 200)
}

for name, (x, y) in locations.items():
    c.drawString(x, y, name)

# Title
c.setFont("Helvetica-Bold", 14)
c.drawString(150, 750, "Shadows Over Rome - Printable Map Layout")

c.save()

file_path