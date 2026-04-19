# Evolux — Waitlist Landing Page

## Setup & Run

```bash
pip install -r requirements.txt
python app.py
```

Open **http://localhost:5000**

## API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | / | Serves landing page |
| POST | /waitlist | Add email to waitlist |
| GET | /waitlist/count | Get signup count |

## Structure
```
evolux-site/
├── app.py           # Flask server (port 5000)
├── requirements.txt
├── README.md
└── frontend/
    └── index.html   # Full landing page
```
