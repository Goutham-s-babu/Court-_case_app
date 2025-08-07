# Indian Court Case Metadata Fetcher

## Target Court:
**Faridabad District Court** (https://districts.ecourts.gov.in/faridabad)

## Features
- Input: Case Type, Case Number, Filing Year
- Scrapes: 
  - Parties involved
  - Filing and Next Hearing Date
  - Latest Order (PDF Link)
- Logs queries and raw HTML to SQLite
- User-friendly UI

## Instructions
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   python app.py
   ```
3. Open browser at `http://localhost:5000`

## Note
This project is for educational/demo purposes. Respect court site T&Cs.