from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import copy

# Colors
DARK_BLUE = RGBColor(0x0D, 0x1B, 0x2A)
ACCENT    = RGBColor(0x1A, 0x8F, 0xE3)
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY= RGBColor(0xF0, 0xF4, 0xF8)
DARK_GRAY = RGBColor(0x33, 0x33, 0x33)
GREEN     = RGBColor(0x27, 0xAE, 0x60)

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)

blank = prs.slide_layouts[6]  # blank layout

def add_rect(slide, l, t, w, h, color, alpha=None):
    shape = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape

def add_text(slide, text, l, t, w, h, size, bold=False, color=WHITE, align=PP_ALIGN.LEFT, italic=False):
    txBox = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return txBox

# ─────────────────────────────────────────────
# SLIDE 1 – Page de garde
# ─────────────────────────────────────────────
s1 = prs.slides.add_slide(blank)
add_rect(s1, 0, 0, 13.33, 7.5, DARK_BLUE)
add_rect(s1, 0, 0, 13.33, 0.08, ACCENT)          # top bar
add_rect(s1, 0, 7.42, 13.33, 0.08, ACCENT)       # bottom bar
add_rect(s1, 0.5, 1.2, 12.33, 0.06, ACCENT)      # separator

add_text(s1, "OFFICE DE LA FORMATION PROFESSIONNELLE", 0.5, 0.25, 12.33, 0.6, 13, bold=False, color=ACCENT, align=PP_ALIGN.CENTER)
add_text(s1, "ET DE LA PROMOTION DU TRAVAIL — OFPPT", 0.5, 0.75, 12.33, 0.5, 13, bold=False, color=ACCENT, align=PP_ALIGN.CENTER)

add_text(s1, "RAPPORT DE STAGE DE FIN DE FORMATION", 0.5, 1.5, 12.33, 0.9, 28, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
add_text(s1, "Projet : Gestion des Événements — BCN", 0.5, 2.55, 12.33, 0.7, 22, bold=False, color=ACCENT, align=PP_ALIGN.CENTER)

add_rect(s1, 3.5, 3.4, 6.33, 0.05, ACCENT)

info = [
    ("Stagiaire :",    "EL MEHDI SOUKLI",          3.8),
    ("Entreprise :",   "BCN",                       4.3),
    ("Filière :",      "Développement Digital",     4.8),
    ("Année :",        "2025 – 2026",               5.3),
]
for label, val, top in info:
    add_text(s1, label, 3.5, top, 2.5, 0.45, 14, bold=True,  color=ACCENT)
    add_text(s1, val,   6.0, top, 5.0, 0.45, 14, bold=False, color=WHITE)

add_text(s1, "ReactJS  •  Laravel  •  MySQL  •  Postman  •  Nmap", 0.5, 6.8, 12.33, 0.5, 12, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)

# ─────────────────────────────────────────────
# SLIDE 2 – Sommaire
# ─────────────────────────────────────────────
s2 = prs.slides.add_slide(blank)
add_rect(s2, 0, 0, 13.33, 7.5, LIGHT_GRAY)
add_rect(s2, 0, 0, 13.33, 1.2, DARK_BLUE)
add_rect(s2, 0, 1.2, 0.08, 6.3, ACCENT)

add_text(s2, "SOMMAIRE", 0.5, 0.3, 12, 0.7, 28, bold=True, color=WHITE)

items = [
    "01  Présentation de l'entreprise BCN",
    "02  Contexte et problématique du projet",
    "03  Analyse et conception",
    "04  Technologies utilisées",
    "05  Architecture du projet",
    "06  Réalisation et implémentation",
    "07  Tests et validation",
    "08  Difficultés et solutions",
    "09  Conclusion et perspectives",
]
col1 = items[:5]
col2 = items[5:]

for i, item in enumerate(col1):
    add_text(s2, item, 0.6, 1.5 + i*0.95, 6.0, 0.7, 15, bold=(i==0), color=DARK_GRAY)

for i, item in enumerate(col2):
    add_text(s2, item, 7.0, 1.5 + i*0.95, 6.0, 0.7, 15, color=DARK_GRAY)

# ─────────────────────────────────────────────
# SLIDE 3 – Présentation BCN
# ─────────────────────────────────────────────
s3 = prs.slides.add_slide(blank)
add_rect(s3, 0, 0, 13.33, 7.5, WHITE)
add_rect(s3, 0, 0, 13.33, 1.2, DARK_BLUE)
add_rect(s3, 0, 1.2, 0.08, 6.3, ACCENT)

add_text(s3, "01  PRÉSENTATION DE L'ENTREPRISE BCN", 0.5, 0.3, 12, 0.7, 22, bold=True, color=WHITE)

add_rect(s3, 0.5, 1.5, 5.8, 5.5, LIGHT_GRAY)
add_rect(s3, 0.5, 1.5, 5.8, 0.06, ACCENT)

add_text(s3, "À propos de BCN", 0.7, 1.6, 5.4, 0.5, 16, bold=True, color=DARK_BLUE)
desc = ("BCN est une entreprise spécialisée dans l'organisation "
        "et la gestion d'événements culturels, professionnels "
        "et de divertissement. Dans le cadre de sa transformation "
        "numérique, BCN a lancé le développement d'une plateforme "
        "web moderne pour centraliser la gestion de ses événements "
        "et améliorer l'expérience client.")
add_text(s3, desc, 0.7, 2.2, 5.4, 3.5, 13, color=DARK_GRAY)

# Info cards right side
cards = [
    ("Secteur",        "Organisation d'événements"),
    ("Projet",         "Application Web Full Stack"),
    ("Utilisateurs",   "Admins + Clients"),
    ("Stack",          "ReactJS · Laravel · MySQL"),
]
for i, (title, val) in enumerate(cards):
    top = 1.5 + i * 1.35
    add_rect(s3, 7.0, top, 5.8, 1.15, LIGHT_GRAY)
    add_rect(s3, 7.0, top, 0.06, 1.15, ACCENT)
    add_text(s3, title, 7.2, top + 0.1, 5.4, 0.4, 12, bold=True, color=ACCENT)
    add_text(s3, val,   7.2, top + 0.55, 5.4, 0.5, 14, bold=False, color=DARK_GRAY)

# ─────────────────────────────────────────────
# SLIDE 4 – Problématique
# ─────────────────────────────────────────────
s4 = prs.slides.add_slide(blank)
add_rect(s4, 0, 0, 13.33, 7.5, WHITE)
add_rect(s4, 0, 0, 13.33, 1.2, DARK_BLUE)
add_rect(s4, 0, 1.2, 0.08, 6.3, ACCENT)

add_text(s4, "02  CONTEXTE ET PROBLÉMATIQUE", 0.5, 0.3, 12, 0.7, 22, bold=True, color=WHITE)

add_text(s4, "Problèmes identifiés", 0.5, 1.4, 6.0, 0.5, 16, bold=True, color=DARK_BLUE)
problems = [
    "❌  Gestion manuelle des réservations",
    "❌  Aucun canal de communication client-admin",
    "❌  Pas de visibilité sur les places disponibles",
    "❌  Risque d'erreurs dans les paiements",
]
for i, p in enumerate(problems):
    add_rect(s4, 0.5, 2.0 + i*1.1, 5.8, 0.85, LIGHT_GRAY)
    add_text(s4, p, 0.7, 2.05 + i*1.1, 5.5, 0.7, 13, color=DARK_GRAY)

add_text(s4, "Solution proposée", 7.0, 1.4, 5.8, 0.5, 16, bold=True, color=DARK_BLUE)
solutions = [
    "✅  CRUD complet des événements (admin)",
    "✅  Réservation 1 ou 2 places (client)",
    "✅  Messagerie intégrée type Gmail",
    "✅  Gestion automatique des places",
]
for i, sol in enumerate(solutions):
    add_rect(s4, 7.0, 2.0 + i*1.1, 5.8, 0.85, RGBColor(0xE8, 0xF8, 0xEE))
    add_rect(s4, 7.0, 2.0 + i*1.1, 0.06, 0.85, GREEN)
    add_text(s4, sol, 7.2, 2.05 + i*1.1, 5.5, 0.7, 13, color=DARK_GRAY)

# ─────────────────────────────────────────────
# SLIDE 5 – Analyse & Conception
# ─────────────────────────────────────────────
s5 = prs.slides.add_slide(blank)
add_rect(s5, 0, 0, 13.33, 7.5, WHITE)
add_rect(s5, 0, 0, 13.33, 1.2, DARK_BLUE)
add_rect(s5, 0, 1.2, 0.08, 6.3, ACCENT)

add_text(s5, "03  ANALYSE ET CONCEPTION", 0.5, 0.3, 12, 0.7, 22, bold=True, color=WHITE)

# Admin column
add_rect(s5, 0.5, 1.4, 5.8, 0.5, DARK_BLUE)
add_text(s5, "👤  ADMINISTRATEUR", 0.7, 1.45, 5.4, 0.4, 14, bold=True, color=WHITE)
admin_items = [
    "Créer / Modifier / Supprimer des événements",
    "Consulter toutes les réservations",
    "Gérer les utilisateurs",
    "Répondre aux messages clients",
    "Tableau de bord statistiques",
]
for i, item in enumerate(admin_items):
    bg = LIGHT_GRAY if i % 2 == 0 else WHITE
    add_rect(s5, 0.5, 1.95 + i*0.95, 5.8, 0.85, bg)
    add_text(s5, "▸  " + item, 0.7, 2.0 + i*0.95, 5.5, 0.75, 12, color=DARK_GRAY)

# Client column
add_rect(s5, 7.0, 1.4, 5.8, 0.5, ACCENT)
add_text(s5, "🛒  CLIENT", 7.2, 1.45, 5.4, 0.4, 14, bold=True, color=WHITE)
client_items = [
    "Inscription et authentification",
    "Consulter les événements (date, prix, places)",
    "Acheter 1 ou 2 places par événement",
    "Envoyer des messages à l'admin",
    "Historique de ses réservations",
]
for i, item in enumerate(client_items):
    bg = LIGHT_GRAY if i % 2 == 0 else WHITE
    add_rect(s5, 7.0, 1.95 + i*0.95, 5.8, 0.85, bg)
    add_text(s5, "▸  " + item, 7.2, 2.0 + i*0.95, 5.5, 0.75, 12, color=DARK_GRAY)

prs.save(r"C:\Users\mahdi\OneDrive\Desktop\doudee\rapport_BCN_part1.pptx")
print("Part 1 saved.")
