# 🕉️ Quote Translator — Hindi · Marathi · Sanskrit

A Flask web application that translates English quotes into **Hindi**, **Marathi**, and **Sanskrit** using Google Translate NLP via the `deep-translator` library.

---

## ✨ Features

- 🌐 Translate English quotes into Hindi, Marathi, and/or Sanskrit
- ☑️ Select one, two, or all three target languages before translating
- 📋 One-click copy button for each translated result
- 💡 Built-in example quotes to get started quickly
- 🔢 Live character counter (500-character limit)
- ⌨️ Keyboard shortcut: `Ctrl + Enter` / `Cmd + Enter` to translate
- ⚡ Skeleton loading animation while translation is in progress
- 🌑 Dark, editorial UI with Cormorant Garamond typography

---

## 🗂️ Project Structure

```
quote_translator/
├── app.py                  # Flask backend & translation logic
├── requirements.txt        # Python dependencies
└── templates/
    └── index.html          # Frontend UI (HTML + CSS + JS)
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/quote-translator.git
cd quote-translator
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
python app.py
```

### 5. Open in browser

```
http://127.0.0.1:5000
```

---

## 🛠️ Tech Stack

| Layer     | Technology                          |
|-----------|-------------------------------------|
| Backend   | Python 3, Flask                     |
| NLP / Translation | `deep-translator` (Google Translate) |
| Frontend  | HTML5, CSS3, Vanilla JavaScript     |
| Fonts     | Cormorant Garamond, DM Sans (Google Fonts) |

---

## 🔌 API Reference

### `POST /translate`

Translates an English quote into the selected languages.

**Request body (JSON):**

```json
{
  "quote": "Knowledge is power.",
  "languages": ["hindi", "marathi", "sanskrit"]
}
```

> `languages` is optional — omitting it defaults to all three.

**Response (JSON):**

```json
{
  "success": true,
  "original": "Knowledge is power.",
  "translations": {
    "hindi": {
      "text": "ज्ञान शक्ति है।",
      "label": "Hindi",
      "script": "हिन्दी",
      "success": true
    },
    "marathi": {
      "text": "ज्ञान हीच शक्ती आहे.",
      "label": "Marathi",
      "script": "मराठी",
      "success": true
    },
    "sanskrit": {
      "text": "ज्ञानं शक्तिः अस्ति।",
      "label": "Sanskrit",
      "script": "संस्कृतम्",
      "success": true
    }
  }
}
```

---

## 📋 Requirements

```
flask>=3.0.0
deep-translator>=1.11.4
```

---

## 📌 Notes

- Requires an active internet connection (uses Google Translate API internally).
- Input is limited to **500 characters** per quote.
- At least **one language** must be selected before translating.

---

## 🙌 Acknowledgements

- [Flask](https://flask.palletsprojects.com/) — lightweight Python web framework
- [deep-translator](https://github.com/nidhaloff/deep-translator) — free & easy translation library
- [Google Fonts](https://fonts.google.com/) — Cormorant Garamond & DM Sans

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
