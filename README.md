## AI Ticket Booking Agent (TicketNew & BookMyShow – Scaffold)

This project is a **starter scaffold** for an AI-assisted ticket booking agent that can:

- Ask the user for their **preferences** (platform, movie/event, showtime, city, number of tickets, seat type, etc.).
- Decide whether to use **TicketNew** or **BookMyShow** based on preferences.
- Hand over the collected details to a **booking provider** implementation.

> ⚠️ **Important**: This scaffold does **not** actually log in, select seats on the real websites, or complete payments.  
You must implement that yourself using tools like **Selenium**, **Playwright**, or vendor APIs (if legally allowed and compliant with their Terms of Service).

---

### How it works (high level)

- `main.py` runs a **CLI conversation** with the user.
- The conversation collects:
  - Preferred platform: `ticketnew` or `bookmyshow` (or auto-select).
  - City and venue (optional text form).
  - Movie or event name.
  - Date and showtime (text or simple formats).
  - Number of tickets.
  - Seat preference (e.g. front/middle/back or category).
- Once information is collected, a **provider** class is called with a `BookingRequest` object.
- Two provider stubs are defined:
  - `TicketNewProvider`
  - `BookMyShowProvider`

You can implement each provider to:

- Open a browser (Selenium, Playwright, etc.).
- Navigate to the respective site.
- Search and select the movie/show.
- Pick showtime and seats.
- Stop at the **payment page** or continue to payment if you integrate a wallet/card flow securely.

---

### Files

- `main.py` – CLI conversation and orchestration logic.
- `requirements.txt` – base dependencies (you can add Selenium/Playwright here).

---

### Running the app

1. **Install dependencies** (Python 3.9+ recommended):

```bash
pip install -r requirements.txt
```

2. **Run the CLI agent**:

```bash
python main.py
```

3. Follow the prompts:
   - Choose platform.
   - Enter movie/event details, showtime, and seat preferences.
   - Confirm the booking summary.

This will end with a **simulated booking call** printed to the console.

---

### Extending with real automation

1. Install a browser automation library, for example:

```bash
pip install playwright
playwright install
```

or

```bash
pip install selenium
```

2. Open `main.py` and implement:

- `TicketNewProvider.book(request: BookingRequest)`
- `BookMyShowProvider.book(request: BookingRequest)`

In those methods:

- Launch the browser.
- Recreate the steps you normally perform manually.
- Use the fields from `BookingRequest` for search, date, and seat choices.

---

### Security & Terms of Service

- Never hard-code or log **passwords** or **payment details**.
- Store secrets in environment variables or a secure secrets manager.
- Check **TicketNew** and **BookMyShow** Terms of Service and legal rules in your country before automating.
- Consider stopping the automation at the **payment confirmation** page and letting the user complete payment manually.

---

### Next ideas

- Replace the simple CLI with:
  - A **web UI** (Flask/FastAPI + React).
  - A **chatbot** interface (Telegram, WhatsApp, etc.).
- Add basic **preference memory**:
  - Default city, favourite theatres, favourite seat rows.
- Integrate with an **LLM API** to interpret more natural language commands.

