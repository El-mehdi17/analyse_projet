from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

DARK_BLUE  = RGBColor(0x0D, 0x1B, 0x2A)
ACCENT     = RGBColor(0x1A, 0x8F, 0xE3)
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xF0, 0xF4, 0xF8)
DARK_GRAY  = RGBColor(0x33, 0x33, 0x33)
GREEN      = RGBColor(0x27, 0xAE, 0x60)
ORANGE     = RGBColor(0xE6, 0x7E, 0x22)

prs = Presentation(r"C:\Users\mahdi\OneDrive\Desktop\doudee\rapport_BCN_part1.pptx")
blank = prs.slide_layouts[6]

def add_rect(slide, l, t, w, h, color):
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

def slide_header(slide, num, title):
    add_rect(slide, 0, 0, 13.33, 7.5, WHITE)
    add_rect(slide, 0, 0, 13.33, 1.2, DARK_BLUE)
    add_rect(slide, 0, 1.2, 0.08, 6.3, ACCENT)
    add_text(slide, f"{num}  {title}", 0.5, 0.3, 12, 0.7, 22, bold=True, color=WHITE)

# ─────────────────────────────────────────────
# SLIDE 6 – Technologies
# ─────────────────────────────────────────────
s6 = prs.slides.add_slide(blank)
slide_header(s6, "04", "TECHNOLOGIES UTILISÉES")

techs = [
    ("ReactJS",  "Frontend SPA",          ACCENT,    "Interface utilisateur dynamique et responsive"),
    ("Laravel",  "Backend API REST",       DARK_BLUE, "Gestion des routes, contrôleurs, modèles"),
    ("MySQL",    "Base de données",        GREEN,     "Stockage des événements, users, réservations"),
    ("Postman",  "Tests API",              ORANGE,    "Validation de tous les endpoints REST"),
    ("Nmap",     "Sécurité réseau",        RGBColor(0x8E,0x44,0xAD), "Scan des ports et analyse de sécurité"),
    ("Sanctum",  "Authentification JWT",   RGBColor(0xC0,0x39,0x2B), "Protection des routes par token Bearer"),
]

cols = [techs[:3], techs[3:]]
x_starts = [0.4, 7.0]

for col_idx, col in enumerate(cols):
    x = x_starts[col_idx]
    for i, (name, role, color, desc) in enumerate(col):
        top = 1.5 + i * 1.85
        add_rect(s6, x, top, 5.8, 1.6, LIGHT_GRAY)
        add_rect(s6, x, top, 0.08, 1.6, color)
        add_rect(s6, x, top, 5.8, 0.5, color)
        add_text(s6, name, x + 0.15, top + 0.05, 3.0, 0.4, 16, bold=True, color=WHITE)
        add_text(s6, role, x + 3.2,  top + 0.08, 2.4, 0.35, 11, color=WHITE, italic=True)
        add_text(s6, desc, x + 0.2,  top + 0.65, 5.3, 0.8,  12, color=DARK_GRAY)

# ─────────────────────────────────────────────
# SLIDE 7 – Architecture
# ─────────────────────────────────────────────
s7 = prs.slides.add_slide(blank)
slide_header(s7, "05", "ARCHITECTURE DU PROJET")

# Architecture diagram boxes
boxes = [
    (0.5,  2.8, 3.5, 1.5, ACCENT,     "FRONTEND\nReactJS (SPA)\nPort 3000"),
    (4.9,  2.8, 3.5, 1.5, DARK_BLUE,  "BACKEND\nLaravel API REST\nPort 8000"),
    (9.3,  2.8, 3.5, 1.5, GREEN,      "DATABASE\nMySQL\nPort 3306"),
]
for l, t, w, h, color, label in boxes:
    add_rect(s7, l, t, w, h, color)
    add_text(s7, label, l+0.1, t+0.15, w-0.2, h-0.2, 13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# Arrows (thin rectangles)
add_rect(s7, 4.0, 3.45, 0.9, 0.12, DARK_GRAY)   # React → Laravel
add_rect(s7, 8.4, 3.45, 0.9, 0.12, DARK_GRAY)   # Laravel → MySQL

add_text(s7, "HTTP / JSON", 3.9, 3.1, 1.2, 0.35, 10, color=DARK_GRAY, align=PP_ALIGN.CENTER)
add_text(s7, "Eloquent ORM", 8.3, 3.1, 1.3, 0.35, 10, color=DARK_GRAY, align=PP_ALIGN.CENTER)

# Layer labels
add_text(s7, "Couche Présentation", 0.5, 4.5, 3.5, 0.4, 11, color=ACCENT, align=PP_ALIGN.CENTER, italic=True)
add_text(s7, "Couche Métier",       4.9, 4.5, 3.5, 0.4, 11, color=DARK_BLUE, align=PP_ALIGN.CENTER, italic=True)
add_text(s7, "Couche Données",      9.3, 4.5, 3.5, 0.4, 11, color=GREEN, align=PP_ALIGN.CENTER, italic=True)

# Auth note
add_rect(s7, 3.5, 5.3, 6.33, 1.5, LIGHT_GRAY)
add_rect(s7, 3.5, 5.3, 0.08, 1.5, ACCENT)
add_text(s7, "Sécurité : Laravel Sanctum (Bearer Token)", 3.7, 5.4, 6.0, 0.5, 13, bold=True, color=DARK_BLUE)
add_text(s7, "Chaque requête protégée envoie un token JWT dans le header Authorization.\nLes rôles admin/client sont vérifiés par un middleware dédié.", 3.7, 5.9, 6.0, 0.8, 11, color=DARK_GRAY)

# ─────────────────────────────────────────────
# SLIDE 8 – Base de données
# ─────────────────────────────────────────────
s8 = prs.slides.add_slide(blank)
slide_header(s8, "05b", "MODÈLE DE LA BASE DE DONNÉES")

tables = [
    ("users",        ["id", "name", "email", "password", "role (admin|client)"],                    0.4,  1.4),
    ("evenements",   ["id", "titre", "date_evenement", "prix", "nombre_places", "places_restantes"], 0.4,  4.2),
    ("reservations", ["id", "user_id (FK)", "evenement_id (FK)", "nombre_places (1-2)", "montant_total", "statut"], 7.0, 1.4),
    ("messages",     ["id", "sender_id (FK)", "receiver_id (FK)", "sujet", "contenu", "lu"],         7.0,  4.8),
]

for tname, fields, x, y in tables:
    h = 0.45 + len(fields) * 0.38
    add_rect(s8, x, y, 5.8, 0.45, DARK_BLUE)
    add_text(s8, f"  {tname}", x, y + 0.04, 5.8, 0.38, 13, bold=True, color=WHITE)
    for j, f in enumerate(fields):
        bg = LIGHT_GRAY if j % 2 == 0 else WHITE
        add_rect(s8, x, y + 0.45 + j*0.38, 5.8, 0.38, bg)
        add_text(s8, f"  {f}", x, y + 0.47 + j*0.38, 5.6, 0.34, 11, color=DARK_GRAY)

# ─────────────────────────────────────────────
# SLIDE 9 – Tests Postman
# ─────────────────────────────────────────────
s9 = prs.slides.add_slide(blank)
slide_header(s9, "07", "TESTS ET VALIDATION — POSTMAN")

# Table header
cols_w = [1.5, 3.5, 3.8, 1.5]
cols_x = [0.4, 1.9, 5.4, 9.2]
headers = ["Méthode", "Endpoint", "Description", "Résultat"]
for i, (hdr, x, w) in enumerate(zip(headers, cols_x, cols_w)):
    add_rect(s9, x, 1.4, w, 0.45, DARK_BLUE)
    add_text(s9, hdr, x+0.05, 1.42, w-0.1, 0.38, 12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

rows = [
    ("POST",   "/api/register",       "Inscription client",          "✅ 201"),
    ("POST",   "/api/login",          "Authentification + Token",    "✅ 200"),
    ("GET",    "/api/evenements",     "Liste des événements",        "✅ 200"),
    ("POST",   "/api/evenements",     "Créer événement (admin)",     "✅ 201"),
    ("PUT",    "/api/evenements/{id}","Modifier événement",          "✅ 200"),
    ("DELETE", "/api/evenements/{id}","Supprimer événement",         "✅ 200"),
    ("POST",   "/api/reservations",   "Réserver 1 ou 2 places",      "✅ 201"),
    ("POST",   "/api/messages",       "Envoyer message",             "✅ 201"),
    ("GET",    "/api/messages",       "Consulter messages",          "✅ 200"),
]
method_colors = {"GET": GREEN, "POST": ACCENT, "PUT": ORANGE, "DELETE": RGBColor(0xC0,0x39,0x2B)}

for i, (method, ep, desc, res) in enumerate(rows):
    bg = LIGHT_GRAY if i % 2 == 0 else WHITE
    for x, w in zip(cols_x, cols_w):
        add_rect(s9, x, 1.85 + i*0.55, w, 0.52, bg)
    mc = method_colors.get(method, DARK_GRAY)
    add_rect(s9, cols_x[0], 1.85 + i*0.55, cols_w[0], 0.52, mc)
    add_text(s9, method, cols_x[0]+0.05, 1.88+i*0.55, cols_w[0]-0.1, 0.42, 11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(s9, ep,     cols_x[1]+0.05, 1.88+i*0.55, cols_w[1]-0.1, 0.42, 10, color=DARK_GRAY)
    add_text(s9, desc,   cols_x[2]+0.05, 1.88+i*0.55, cols_w[2]-0.1, 0.42, 11, color=DARK_GRAY)
    add_text(s9, res,    cols_x[3]+0.05, 1.88+i*0.55, cols_w[3]-0.1, 0.42, 11, bold=True, color=GREEN, align=PP_ALIGN.CENTER)

# ─────────────────────────────────────────────
# SLIDE 10 – Tests Nmap
# ─────────────────────────────────────────────
s10 = prs.slides.add_slide(blank)
slide_header(s10, "07b", "TESTS RÉSEAU — NMAP")

add_text(s10, "Commande utilisée :", 0.5, 1.4, 6.0, 0.4, 13, bold=True, color=DARK_BLUE)
add_rect(s10, 0.5, 1.85, 12.33, 0.6, DARK_BLUE)
add_text(s10, "  nmap -sV localhost", 0.5, 1.88, 12.0, 0.5, 13, color=ACCENT, italic=True)

nmap_rows = [
    ("80/tcp",   "HTTP Apache",  "Ouvert", "Normal — serveur web",          GREEN),
    ("3306/tcp", "MySQL 8.0",    "Ouvert", "⚠️ Restreindre en production",  ORANGE),
    ("8000/tcp", "Laravel API",  "Ouvert", "Normal — développement",        GREEN),
    ("3000/tcp", "React Dev",    "Ouvert", "Normal — développement",        GREEN),
]
nmap_headers = ["Port", "Service", "État", "Recommandation"]
nmap_x = [0.5, 2.5, 5.0, 6.8]
nmap_w = [1.8, 2.3, 1.6, 5.5]

for i, (hdr, x, w) in enumerate(zip(nmap_headers, nmap_x, nmap_w)):
    add_rect(s10, x, 2.65, w, 0.45, DARK_BLUE)
    add_text(s10, hdr, x+0.05, 2.67, w-0.1, 0.38, 12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

for i, (port, svc, state, reco, color) in enumerate(nmap_rows):
    bg = LIGHT_GRAY if i % 2 == 0 else WHITE
    for x, w in zip(nmap_x, nmap_w):
        add_rect(s10, x, 3.15 + i*0.7, w, 0.62, bg)
    add_text(s10, port,  nmap_x[0]+0.05, 3.18+i*0.7, nmap_w[0]-0.1, 0.52, 12, bold=True, color=DARK_BLUE)
    add_text(s10, svc,   nmap_x[1]+0.05, 3.18+i*0.7, nmap_w[1]-0.1, 0.52, 12, color=DARK_GRAY)
    add_rect(s10, nmap_x[2]+0.2, 3.22+i*0.7, 1.0, 0.38, color)
    add_text(s10, state, nmap_x[2]+0.2, 3.22+i*0.7, 1.0, 0.38, 10, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(s10, reco,  nmap_x[3]+0.05, 3.18+i*0.7, nmap_w[3]-0.1, 0.52, 11, color=DARK_GRAY)

# ─────────────────────────────────────────────
# SLIDE 11 – Difficultés & Solutions
# ─────────────────────────────────────────────
s11 = prs.slides.add_slide(blank)
slide_header(s11, "08", "DIFFICULTÉS RENCONTRÉES ET SOLUTIONS")

challenges = [
    ("CORS React ↔ Laravel",      "Configuration du middleware CORS dans config/cors.php"),
    ("Gestion des rôles",          "Création d'un AdminMiddleware personnalisé dans Laravel"),
    ("Places en temps réel",       "Transactions MySQL pour éviter les conflits de concurrence"),
    ("Authentification sécurisée", "Utilisation de Laravel Sanctum (Bearer Token)"),
    ("Validation des données",     "Form Requests Laravel pour centraliser la validation"),
    ("Erreurs API côté React",     "Intercepteurs Axios globaux pour gérer les erreurs HTTP"),
]

for i, (prob, sol) in enumerate(challenges):
    col = i % 2
    row = i // 2
    x = 0.4 + col * 6.5
    y = 1.5 + row * 1.85
    add_rect(s11, x, y, 6.0, 1.6, LIGHT_GRAY)
    add_rect(s11, x, y, 6.0, 0.5, DARK_BLUE)
    add_rect(s11, x, y, 0.08, 1.6, ACCENT)
    add_text(s11, prob, x+0.15, y+0.07, 5.7, 0.38, 13, bold=True, color=WHITE)
    add_text(s11, sol,  x+0.15, y+0.65, 5.7, 0.85, 12, color=DARK_GRAY)

# ─────────────────────────────────────────────
# SLIDE 12 – Conclusion
# ─────────────────────────────────────────────
s12 = prs.slides.add_slide(blank)
add_rect(s12, 0, 0, 13.33, 7.5, DARK_BLUE)
add_rect(s12, 0, 0, 13.33, 0.08, ACCENT)
add_rect(s12, 0, 7.42, 13.33, 0.08, ACCENT)

add_text(s12, "09  CONCLUSION ET PERSPECTIVES", 0.5, 0.3, 12.33, 0.7, 22, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
add_rect(s12, 3.5, 1.1, 6.33, 0.05, ACCENT)

achieved = [
    "✅  CRUD complet des événements par l'admin",
    "✅  Réservation 1 ou 2 places par client",
    "✅  Messagerie client-admin intégrée",
    "✅  API testée et validée avec Postman",
    "✅  Sécurité réseau analysée avec Nmap",
]
add_text(s12, "Réalisations", 0.5, 1.3, 5.8, 0.5, 16, bold=True, color=ACCENT)
for i, item in enumerate(achieved):
    add_text(s12, item, 0.5, 1.9 + i*0.8, 5.8, 0.65, 13, color=WHITE)

perspectives = [
    "🔜  Paiement en ligne (Stripe / PayPal)",
    "🔜  Application mobile React Native",
    "🔜  Notifications temps réel (WebSockets)",
    "🔜  QR Code pour les billets",
    "🔜  Déploiement cloud (AWS / DigitalOcean)",
]
add_text(s12, "Perspectives", 7.0, 1.3, 5.8, 0.5, 16, bold=True, color=ACCENT)
for i, item in enumerate(perspectives):
    add_text(s12, item, 7.0, 1.9 + i*0.8, 5.8, 0.65, 13, color=WHITE)

add_rect(s12, 2.0, 6.3, 9.33, 0.8, RGBColor(0x1A, 0x2E, 0x44))
add_text(s12, "EL MEHDI SOUKLI  •  BCN  •  OFPPT  •  2025–2026", 2.0, 6.35, 9.33, 0.6, 13, color=ACCENT, align=PP_ALIGN.CENTER)

prs.save(r"C:\Users\mahdi\OneDrive\Desktop\rapport_stage_BCN.pptx")
print("PowerPoint final saved to Desktop.")
