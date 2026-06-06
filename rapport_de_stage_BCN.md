# RAPPORT DE STAGE

---

**Office de la Formation Professionnelle et de la Promotion du Travail**
**OFPPT**

---

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│              RAPPORT DE STAGE DE FIN DE FORMATION          │
│                                                             │
│         Filière : Développement Digital / Web Full Stack    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

**Stagiaire :** EL MEHDI SOUKLI
**Entreprise d'accueil :** BCN
**Période de stage :** [Dates du stage]
**Encadrant entreprise :** [Nom de l'encadrant]
**Encadrant OFPPT :** [Nom du formateur]
**Année de formation :** 2025 – 2026

---

## REMERCIEMENTS

Je tiens à exprimer ma sincère gratitude à l'ensemble de l'équipe de l'entreprise **BCN** pour m'avoir accueilli et accompagné tout au long de cette période de stage.

Je remercie particulièrement mon encadrant en entreprise pour ses conseils précieux, sa disponibilité et son soutien constant durant la réalisation du projet.

Je remercie également mon formateur à l'OFPPT pour son suivi pédagogique et ses orientations tout au long de ma formation.

Enfin, je remercie tous mes collègues stagiaires pour l'ambiance de travail agréable et l'entraide mutuelle.

---

## TABLE DES MATIÈRES

1. Introduction générale
2. Présentation de l'organisme d'accueil
3. Contexte et problématique du projet
4. Analyse et conception
   - 4.1 Besoins fonctionnels
   - 4.2 Besoins non fonctionnels
   - 4.3 Diagramme des cas d'utilisation
   - 4.4 Modèle de la base de données
5. Technologies utilisées
6. Architecture du projet
7. Réalisation et implémentation
   - 7.1 Backend – Laravel
   - 7.2 Frontend – ReactJS
   - 7.3 Base de données – MySQL
8. Tests et validation
   - 8.1 Tests API avec Postman
   - 8.2 Tests réseau avec Nmap
9. Difficultés rencontrées et solutions
10. Conclusion et perspectives
11. Annexes

---

## 1. INTRODUCTION GÉNÉRALE

Dans le cadre de ma formation en Développement Digital à l'OFPPT, j'ai effectué un stage de fin de formation au sein de l'entreprise **BCN**. Ce stage m'a permis de mettre en pratique les connaissances théoriques acquises durant ma formation et de m'immerger dans le monde professionnel du développement web.

Le projet qui m'a été confié consiste en la conception et le développement d'une **application web de gestion des événements**. Cette plateforme permet à l'entreprise BCN de gérer ses événements de manière efficace, tout en offrant aux clients une interface intuitive pour consulter, réserver et acheter des places pour les événements disponibles.

Ce rapport présente le travail réalisé durant le stage, en détaillant les étapes de conception, de développement et de test de l'application.

---

## 2. PRÉSENTATION DE L'ORGANISME D'ACCUEIL

### 2.1 Présentation de BCN

**BCN** est une entreprise spécialisée dans l'organisation et la gestion d'événements. Elle propose une variété d'événements culturels, professionnels et de divertissement à destination d'un large public.

| Informations | Détails |
|---|---|
| **Raison sociale** | BCN |
| **Secteur d'activité** | Organisation d'événements |
| **Domaine** | Services numériques et événementiels |

### 2.2 Contexte du stage

Dans le cadre de sa transformation numérique, BCN a souhaité développer une plateforme web moderne pour centraliser la gestion de ses événements et améliorer l'expérience de ses clients.

---

## 3. CONTEXTE ET PROBLÉMATIQUE DU PROJET

### 3.1 Problématique

Avant ce projet, la gestion des événements chez BCN se faisait de manière manuelle, ce qui engendrait plusieurs problèmes :

- Difficulté à suivre les réservations et les places disponibles
- Absence d'un canal de communication direct entre les clients et l'administration
- Manque de visibilité sur les événements à venir (dates, prix, disponibilités)
- Risque d'erreurs dans la gestion des paiements et des inscriptions

### 3.2 Solution proposée

Développement d'une **application web full stack** permettant :

- Aux **administrateurs** de créer, modifier et supprimer des événements
- Aux **clients** de consulter les événements, acheter des places et communiquer avec l'administration
- Une gestion automatisée des places disponibles, des dates et des prix

---

## 4. ANALYSE ET CONCEPTION

### 4.1 Besoins Fonctionnels

#### Côté Administrateur :
- Authentification sécurisée (login/logout)
- Créer un nouvel événement (titre, description, date, prix, nombre de places)
- Modifier les informations d'un événement existant
- Supprimer un événement
- Consulter la liste de tous les événements
- Gérer les réservations des clients
- Recevoir et répondre aux messages des clients (système de messagerie type Gmail)
- Consulter le tableau de bord avec les statistiques

#### Côté Client :
- Inscription et authentification
- Consulter la liste des événements disponibles
- Voir les détails d'un événement (date, prix, places restantes)
- Acheter une ou deux places pour un événement
- Envoyer des messages à l'administration
- Consulter l'historique de ses réservations

### 4.2 Besoins Non Fonctionnels

| Critère | Description |
|---|---|
| **Performance** | Temps de réponse rapide des API |
| **Sécurité** | Authentification JWT, protection des routes |
| **Disponibilité** | Application accessible 24h/24 |
| **Ergonomie** | Interface intuitive et responsive |
| **Maintenabilité** | Code structuré et documenté |

### 4.3 Cas d'Utilisation

```
┌─────────────────────────────────────────────────────────────────┐
│                    SYSTÈME BCN ÉVÉNEMENTS                       │
│                                                                 │
│  ┌──────────┐                          ┌──────────────────┐    │
│  │  ADMIN   │──── Gérer événements ───▶│  Créer/Modifier  │    │
│  │          │──── Voir réservations ──▶│  Supprimer       │    │
│  │          │──── Répondre messages ──▶│  Tableau de bord │    │
│  └──────────┘                          └──────────────────┘    │
│                                                                 │
│  ┌──────────┐                          ┌──────────────────┐    │
│  │  CLIENT  │──── Voir événements ────▶│  Liste événements│    │
│  │          │──── Acheter places ─────▶│  Détails + Prix  │    │
│  │          │──── Envoyer message ────▶│  Messagerie      │    │
│  └──────────┘                          └──────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
```

### 4.4 Modèle de la Base de Données

#### Tables principales :

**Table `users`**
| Champ | Type | Description |
|---|---|---|
| id | INT (PK) | Identifiant unique |
| name | VARCHAR(255) | Nom complet |
| email | VARCHAR(255) | Adresse email (unique) |
| password | VARCHAR(255) | Mot de passe hashé |
| role | ENUM('admin','client') | Rôle de l'utilisateur |
| created_at | TIMESTAMP | Date de création |

**Table `evenements`**
| Champ | Type | Description |
|---|---|---|
| id | INT (PK) | Identifiant unique |
| titre | VARCHAR(255) | Titre de l'événement |
| description | TEXT | Description détaillée |
| date_evenement | DATETIME | Date et heure de l'événement |
| prix | DECIMAL(10,2) | Prix par place (MAD) |
| nombre_places | INT | Nombre total de places |
| places_restantes | INT | Places encore disponibles |
| image | VARCHAR(255) | Image de l'événement |
| created_at | TIMESTAMP | Date de création |

**Table `reservations`**
| Champ | Type | Description |
|---|---|---|
| id | INT (PK) | Identifiant unique |
| user_id | INT (FK) | Référence client |
| evenement_id | INT (FK) | Référence événement |
| nombre_places | INT | Nombre de places achetées (1 ou 2) |
| montant_total | DECIMAL(10,2) | Montant payé |
| statut | ENUM('en_attente','confirmé','annulé') | Statut de la réservation |
| created_at | TIMESTAMP | Date de réservation |

**Table `messages`**
| Champ | Type | Description |
|---|---|---|
| id | INT (PK) | Identifiant unique |
| sender_id | INT (FK) | Expéditeur (client) |
| receiver_id | INT (FK) | Destinataire (admin) |
| sujet | VARCHAR(255) | Sujet du message |
| contenu | TEXT | Corps du message |
| lu | BOOLEAN | Message lu ou non |
| created_at | TIMESTAMP | Date d'envoi |

---

## 5. TECHNOLOGIES UTILISÉES

### 5.1 Stack Technique

```
┌─────────────────────────────────────────────────────────────┐
│                    STACK TECHNOLOGIQUE                      │
│                                                             │
│   FRONTEND          BACKEND           BASE DE DONNÉES       │
│  ┌─────────┐      ┌─────────┐        ┌─────────────┐       │
│  │ ReactJS │◀────▶│ Laravel │◀──────▶│    MySQL    │       │
│  │  (SPA)  │      │  (API)  │        │  (Données)  │       │
│  └─────────┘      └─────────┘        └─────────────┘       │
│                                                             │
│   TESTS                                                     │
│  ┌─────────┐      ┌─────────┐                              │
│  │ Postman │      │  Nmap   │                              │
│  │  (API)  │      │(Réseau) │                              │
│  └─────────┘      └─────────┘                              │
└─────────────────────────────────────────────────────────────┘
```

### 5.2 Description des Technologies

| Technologie | Version | Rôle |
|---|---|---|
| **ReactJS** | 18.x | Framework frontend (SPA) |
| **Laravel** | 10.x | Framework backend (API REST) |
| **MySQL** | 8.x | Système de gestion de base de données |
| **Postman** | Latest | Test et documentation des API |
| **Nmap** | 7.x | Scan et test de sécurité réseau |
| **Axios** | Latest | Requêtes HTTP côté React |
| **JWT / Sanctum** | Latest | Authentification sécurisée |
| **Tailwind CSS** | 3.x | Stylisation de l'interface |

---

## 6. ARCHITECTURE DU PROJET

### 6.1 Architecture Générale (MVC + API REST)

```
CLIENT (Navigateur)
        │
        │ HTTP Requests (JSON)
        ▼
┌───────────────────┐
│   ReactJS (SPA)   │  ◀── Composants, Pages, Hooks
│   Port: 3000      │
└────────┬──────────┘
         │ API Calls (Axios)
         ▼
┌───────────────────┐
│  Laravel API      │  ◀── Routes, Controllers, Models
│  Port: 8000       │
│  (REST API)       │
└────────┬──────────┘
         │ Eloquent ORM
         ▼
┌───────────────────┐
│     MySQL DB      │  ◀── Tables, Relations
│   Port: 3306      │
└───────────────────┘
```

### 6.2 Structure du Backend Laravel

```
BCN_back/
├── app/
│   ├── Http/
│   │   ├── Controllers/
│   │   │   ├── AuthController.php
│   │   │   ├── EvenementController.php
│   │   │   ├── ReservationController.php
│   │   │   └── MessageController.php
│   │   └── Middleware/
│   │       └── AdminMiddleware.php
│   └── Models/
│       ├── User.php
│       ├── Evenement.php
│       ├── Reservation.php
│       └── Message.php
├── database/
│   └── migrations/
├── routes/
│   └── api.php
└── .env
```

### 6.3 Structure du Frontend ReactJS

```
BCN_front/
├── src/
│   ├── components/
│   │   ├── Navbar.jsx
│   │   ├── EventCard.jsx
│   │   └── MessageBox.jsx
│   ├── pages/
│   │   ├── Home.jsx
│   │   ├── Login.jsx
│   │   ├── Register.jsx
│   │   ├── Events.jsx
│   │   ├── EventDetail.jsx
│   │   ├── Dashboard.jsx (Admin)
│   │   └── Messages.jsx
│   ├── services/
│   │   └── api.js
│   └── App.jsx
└── package.json
```

---

## 7. RÉALISATION ET IMPLÉMENTATION

### 7.1 Backend – Laravel

#### Routes API principales (`routes/api.php`)

```php
// Routes publiques
Route::post('/register', [AuthController::class, 'register']);
Route::post('/login', [AuthController::class, 'login']);
Route::get('/evenements', [EvenementController::class, 'index']);
Route::get('/evenements/{id}', [EvenementController::class, 'show']);

// Routes protégées (client + admin)
Route::middleware('auth:sanctum')->group(function () {
    Route::post('/logout', [AuthController::class, 'logout']);
    Route::post('/reservations', [ReservationController::class, 'store']);
    Route::get('/mes-reservations', [ReservationController::class, 'mesReservations']);
    Route::post('/messages', [MessageController::class, 'store']);
    Route::get('/messages', [MessageController::class, 'index']);
});

// Routes admin uniquement
Route::middleware(['auth:sanctum', 'admin'])->group(function () {
    Route::post('/evenements', [EvenementController::class, 'store']);
    Route::put('/evenements/{id}', [EvenementController::class, 'update']);
    Route::delete('/evenements/{id}', [EvenementController::class, 'destroy']);
    Route::get('/reservations', [ReservationController::class, 'index']);
    Route::get('/dashboard', [DashboardController::class, 'stats']);
});
```

#### Exemple de Controller – EvenementController

```php
class EvenementController extends Controller
{
    public function index()
    {
        return response()->json(Evenement::all(), 200);
    }

    public function store(Request $request)
    {
        $request->validate([
            'titre'          => 'required|string|max:255',
            'date_evenement' => 'required|date',
            'prix'           => 'required|numeric|min:0',
            'nombre_places'  => 'required|integer|min:1',
        ]);

        $evenement = Evenement::create($request->all());
        return response()->json($evenement, 201);
    }

    public function destroy($id)
    {
        Evenement::findOrFail($id)->delete();
        return response()->json(['message' => 'Événement supprimé'], 200);
    }
}
```

#### Gestion des Réservations

```php
class ReservationController extends Controller
{
    public function store(Request $request)
    {
        $request->validate([
            'evenement_id'  => 'required|exists:evenements,id',
            'nombre_places' => 'required|integer|min:1|max:2',
        ]);

        $evenement = Evenement::findOrFail($request->evenement_id);

        if ($evenement->places_restantes < $request->nombre_places) {
            return response()->json(['error' => 'Places insuffisantes'], 400);
        }

        $reservation = Reservation::create([
            'user_id'       => auth()->id(),
            'evenement_id'  => $request->evenement_id,
            'nombre_places' => $request->nombre_places,
            'montant_total' => $evenement->prix * $request->nombre_places,
            'statut'        => 'confirmé',
        ]);

        $evenement->decrement('places_restantes', $request->nombre_places);

        return response()->json($reservation, 201);
    }
}
```

### 7.2 Frontend – ReactJS

#### Service API (`src/services/api.js`)

```javascript
import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  headers: { 'Content-Type': 'application/json' },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

export default api;
```

#### Page des Événements (`src/pages/Events.jsx`)

```jsx
import { useEffect, useState } from 'react';
import api from '../services/api';
import EventCard from '../components/EventCard';

export default function Events() {
  const [events, setEvents] = useState([]);

  useEffect(() => {
    api.get('/evenements').then(res => setEvents(res.data));
  }, []);

  return (
    <div className="grid grid-cols-3 gap-4 p-6">
      {events.map(event => (
        <EventCard key={event.id} event={event} />
      ))}
    </div>
  );
}
```

#### Composant EventCard

```jsx
export default function EventCard({ event }) {
  return (
    <div className="border rounded-lg p-4 shadow">
      <h2 className="text-xl font-bold">{event.titre}</h2>
      <p>📅 {new Date(event.date_evenement).toLocaleDateString('fr-FR')}</p>
      <p>💰 {event.prix} MAD / place</p>
      <p>🎟️ {event.places_restantes} places restantes</p>
      <a href={`/evenements/${event.id}`} className="btn-primary">
        Voir détails
      </a>
    </div>
  );
}
```

#### Système de Messagerie (type Gmail)

```jsx
export default function Messages() {
  const [messages, setMessages] = useState([]);
  const [newMessage, setNewMessage] = useState({ sujet: '', contenu: '' });

  const sendMessage = async (e) => {
    e.preventDefault();
    await api.post('/messages', newMessage);
    setNewMessage({ sujet: '', contenu: '' });
  };

  useEffect(() => {
    api.get('/messages').then(res => setMessages(res.data));
  }, []);

  return (
    <div className="flex h-screen">
      {/* Liste des messages */}
      <div className="w-1/3 border-r overflow-y-auto">
        {messages.map(msg => (
          <div key={msg.id} className="p-3 border-b hover:bg-gray-50 cursor-pointer">
            <p className="font-semibold">{msg.sujet}</p>
            <p className="text-sm text-gray-500">{msg.created_at}</p>
          </div>
        ))}
      </div>
      {/* Formulaire nouveau message */}
      <div className="w-2/3 p-6">
        <form onSubmit={sendMessage}>
          <input
            placeholder="Sujet"
            value={newMessage.sujet}
            onChange={e => setNewMessage({...newMessage, sujet: e.target.value})}
            className="w-full border p-2 mb-3 rounded"
          />
          <textarea
            placeholder="Votre message..."
            value={newMessage.contenu}
            onChange={e => setNewMessage({...newMessage, contenu: e.target.value})}
            className="w-full border p-2 mb-3 rounded h-40"
          />
          <button type="submit" className="bg-blue-600 text-white px-6 py-2 rounded">
            Envoyer
          </button>
        </form>
      </div>
    </div>
  );
}
```

### 7.3 Base de Données – MySQL

#### Migration principale

```sql
-- Table des événements
CREATE TABLE evenements (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    titre            VARCHAR(255) NOT NULL,
    description      TEXT,
    date_evenement   DATETIME NOT NULL,
    prix             DECIMAL(10,2) NOT NULL,
    nombre_places    INT NOT NULL,
    places_restantes INT NOT NULL,
    image            VARCHAR(255),
    created_at       TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at       TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Table des réservations
CREATE TABLE reservations (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    user_id        INT NOT NULL,
    evenement_id   INT NOT NULL,
    nombre_places  INT NOT NULL CHECK (nombre_places BETWEEN 1 AND 2),
    montant_total  DECIMAL(10,2) NOT NULL,
    statut         ENUM('en_attente','confirmé','annulé') DEFAULT 'en_attente',
    created_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (evenement_id) REFERENCES evenements(id) ON DELETE CASCADE
);

-- Table des messages
CREATE TABLE messages (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    sender_id   INT NOT NULL,
    receiver_id INT NOT NULL,
    sujet       VARCHAR(255) NOT NULL,
    contenu     TEXT NOT NULL,
    lu          BOOLEAN DEFAULT FALSE,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (sender_id) REFERENCES users(id),
    FOREIGN KEY (receiver_id) REFERENCES users(id)
);
```

---

## 8. TESTS ET VALIDATION

### 8.1 Tests API avec Postman

Postman a été utilisé pour tester toutes les routes de l'API REST développée avec Laravel.

#### Exemples de tests effectués :

| Méthode | Endpoint | Description | Résultat |
|---|---|---|---|
| POST | `/api/register` | Inscription d'un client | ✅ 201 Created |
| POST | `/api/login` | Authentification | ✅ 200 OK + Token |
| GET | `/api/evenements` | Liste des événements | ✅ 200 OK |
| POST | `/api/evenements` | Créer un événement (admin) | ✅ 201 Created |
| PUT | `/api/evenements/1` | Modifier un événement | ✅ 200 OK |
| DELETE | `/api/evenements/1` | Supprimer un événement | ✅ 200 OK |
| POST | `/api/reservations` | Réserver des places | ✅ 201 Created |
| POST | `/api/messages` | Envoyer un message | ✅ 201 Created |
| GET | `/api/messages` | Consulter les messages | ✅ 200 OK |

#### Exemple de requête Postman – Créer un événement :

```json
POST http://localhost:8000/api/evenements
Authorization: Bearer {token_admin}
Content-Type: application/json

{
  "titre": "Concert de Jazz BCN",
  "description": "Une soirée musicale exceptionnelle",
  "date_evenement": "2026-06-15 20:00:00",
  "prix": 150.00,
  "nombre_places": 200
}
```

**Réponse :**
```json
{
  "id": 1,
  "titre": "Concert de Jazz BCN",
  "date_evenement": "2026-06-15 20:00:00",
  "prix": "150.00",
  "nombre_places": 200,
  "places_restantes": 200,
  "created_at": "2026-05-16T17:00:00.000000Z"
}
```

#### Test de sécurité – Accès non autorisé :

```json
GET http://localhost:8000/api/dashboard
(sans token)

Réponse : 401 Unauthorized
{
  "message": "Unauthenticated."
}
```

### 8.2 Tests Réseau avec Nmap

Nmap (Network Mapper) a été utilisé pour analyser la sécurité réseau du serveur hébergeant l'application.

#### Commandes utilisées :

```bash
# Scan des ports ouverts sur le serveur local
nmap -sV localhost

# Résultats obtenus :
PORT     STATE SERVICE VERSION
80/tcp   open  http    Apache httpd 2.4
3306/tcp open  mysql   MySQL 8.0
8000/tcp open  http    Laravel Development Server
3000/tcp open  http    Node.js (React Dev Server)
```

#### Analyse des résultats :

| Port | Service | Statut | Action |
|---|---|---|---|
| 80 | HTTP Apache | Ouvert | Normal (serveur web) |
| 3306 | MySQL | Ouvert | ⚠️ À restreindre en production |
| 8000 | Laravel API | Ouvert | Normal (développement) |
| 3000 | React Dev | Ouvert | Normal (développement) |

**Recommandations de sécurité identifiées :**
- Fermer le port MySQL (3306) aux connexions externes en production
- Utiliser HTTPS (port 443) au lieu de HTTP en production
- Configurer un pare-feu pour limiter les accès

---

## 9. DIFFICULTÉS RENCONTRÉES ET SOLUTIONS

| Difficulté | Solution apportée |
|---|---|
| **CORS entre React et Laravel** | Configuration du middleware CORS dans Laravel (`config/cors.php`) |
| **Gestion des rôles (admin/client)** | Création d'un middleware `AdminMiddleware` personnalisé |
| **Mise à jour des places en temps réel** | Utilisation de transactions MySQL pour éviter les conflits |
| **Authentification JWT** | Utilisation de Laravel Sanctum pour la gestion des tokens |
| **Validation des données** | Utilisation des Form Requests de Laravel pour centraliser la validation |
| **Gestion des erreurs API** | Intercepteurs Axios côté React pour gérer les erreurs globalement |

---

## 10. CONCLUSION ET PERSPECTIVES

### Conclusion

Ce stage au sein de l'entreprise **BCN** m'a permis de développer une application web complète de **gestion des événements**, en utilisant une stack technologique moderne : **ReactJS** pour le frontend, **Laravel** pour le backend API, et **MySQL** pour la base de données.

Le projet répond aux besoins identifiés :
- ✅ Les administrateurs peuvent gérer les événements (CRUD complet)
- ✅ Les clients peuvent consulter et réserver jusqu'à 2 places par événement
- ✅ Un système de messagerie permet la communication client-admin
- ✅ Les API ont été testées et validées avec Postman
- ✅ La sécurité réseau a été analysée avec Nmap

Ce stage m'a permis de consolider mes compétences en développement web full stack et de découvrir les réalités du travail en entreprise.

### Perspectives d'amélioration

- Intégration d'un système de paiement en ligne (Stripe, PayPal)
- Développement d'une application mobile (React Native)
- Ajout de notifications en temps réel (WebSockets / Pusher)
- Mise en place d'un système de QR code pour les billets
- Déploiement sur un serveur cloud (AWS, DigitalOcean)

---

## 11. ANNEXES

### Annexe A – Captures d'écran de l'application

*(Insérer ici les captures d'écran des interfaces)*

- Page d'accueil avec la liste des événements
- Page de détail d'un événement
- Formulaire de réservation
- Interface de messagerie
- Dashboard administrateur

### Annexe B – Captures Postman

*(Insérer ici les captures des tests API Postman)*

### Annexe C – Résultats Nmap

*(Insérer ici les captures des scans Nmap)*

### Annexe D – Diagramme Entité-Relation

```
USERS ──────────────── RESERVATIONS ──────────────── EVENEMENTS
  │                                                        │
  │                                                        │
  └──────────────────── MESSAGES ─────────────────────────┘
                    (sender / receiver)
```

---

*Rapport de stage rédigé par EL MEHDI SOUKLI*
*Formation : Développement Digital – OFPPT*
*Année : 2025-2026*
*Entreprise : BCN – Gestion des Événements*
