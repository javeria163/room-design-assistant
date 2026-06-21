# 🛋️ Room Design Assistant

An AI vision-powered interior design tool. Upload a room photo and get a complete style analysis, a visual moodboard, and shoppable furniture recommendations — in two modes: improve an existing room, or furnish an empty one from scratch.

---

## 📸 Demo

### App Overview
![App Overview](screenshot1.png)

### 🛋️ Mode 1 — Improve My Room
Upload a furnished room and get an AI breakdown of its style, plus upgrade suggestions.

![Improve Mode Summary](screenshot2.png)

**Visual Moodboard** — recommended pieces laid out by category
![Moodboard](screenshot3.png)

**Recommendations** — specific items, price ranges, and search links
![Recommendations](screenshot4.png)

### 🏠 Mode 2 — Furnish An Empty Room
Upload a bare room and get a full design plan from scratch — wall color, furniture placement, lighting, and decor.

![Furnish Mode Summary](screenshot5.png)

**Layout Plan** — exactly where each piece should go
![Layout Plan](screenshot6.png)

---

## ✨ Features

**Mode 1 — Improve My Room** (tabs shown after analysis)
| Tab | What it shows |
|---|---|
| 🎨 Palette | Color palette extracted from the photo |
| 🪑 Furniture | Existing furniture detected in the room |
| ⚠️ Issues | Layout problems the AI identified |
| 🎭 Moodboard | Visual concept board of recommended pieces |
| 📐 Layout Plan | Where each new/replacement piece should go |
| ✨ Recommendations | Specific items, prices, and search links |

**Mode 2 — Furnish An Empty Room** (tabs shown after analysis)
| Tab | What it shows |
|---|---|
| 🖌️ Palette & Paint | Suggested wall color + full color palette |
| 🎭 Moodboard | Visual concept board of the full shopping list |
| 📐 Layout Plan | Complete furniture placement plan |
| 💡 Lighting | Lighting fixture suggestions and placement |
| 🖼️ Wall Decor | Art/decor suggestions and placement |
| 🛒 Shopping List | Full list of items with prices and search links |

**Shared across both modes**
- 🔍 AI vision analysis of the uploaded photo
- 🔗 Shareable result links
- 🗂️ Tabbed UI — no long scrolling, click between sections

---

## 🧠 How It Works

```
Room Photo Upload
       ↓
Groq Vision Model (Llama 4 Scout)
       ↓
Structured JSON Analysis
   (style, colors, furniture, layout, recommendations)
       ↓
FastAPI Backend
       ↓
Tabbed Web Dashboard + Shareable Link
```

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/javeria163/room-design-assistant
cd room-design-assistant
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up `.env`
```
GROQ_API_KEY=your_groq_key_here
```

Get a free key at [console.groq.com](https://console.groq.com)

### 5. Run the app
```bash
python main.py
```

Open `http://localhost:8000`

---

## 🎮 How to Use

1. Choose a mode: **Improve my room** or **Furnish an empty room**
2. Upload a photo (click or drag-and-drop)
3. Click **Analyze My Room**
4. Browse results across tabs: Palette, Moodboard, Layout Plan, Recommendations, etc.
5. Click **Copy Share Link** to share your results

---

## 🛠️ Tech Stack

- **Python 3.11**
- **Groq API** — `meta-llama/llama-4-scout-17b-16e-instruct` (vision model)
- **FastAPI + Uvicorn** — backend server
- **Pillow** — image preprocessing/resizing
- **Vanilla HTML/CSS/JS** — tabbed frontend, no framework

---

## 📁 Project Structure

```
room-design-assistant/
├── static/
│   └── index.html          # Tabbed two-mode frontend
├── data/
│   ├── uploads/             # User-uploaded room photos
│   └── results/             # Saved analysis JSON (for sharing)
├── main.py                  # FastAPI server, upload + share routes
├── vision_analyzer.py       # Groq vision prompts for both modes
├── requirements.txt
├── .env                     # API key (never committed)
└── README.md
