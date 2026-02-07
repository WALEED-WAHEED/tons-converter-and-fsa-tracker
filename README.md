# Unit Converter & FSA Monitor

Two Python programs: a **US tons to imperial tons** conversion table and an **FSA (Flexible Spending Account)** expenditure tracker.

## Requirements

- **Python 3.8+** (walrus operator `:=` is used in the tons converter)

## What's Included

| File | Description |
|------|-------------|
| `us_tons_to_imperial_tons.py` | Prints a table of US (short) tons and equivalent imperial (long) tons. You choose start, stop, and step. |
| `fsa_monitor.py` | Tracks FSA expenditures vs. your annual contribution and reports if you're at, above, or below. |

Both programs include **pseudocode** at the top of the source file.

---

## How to Run

From the project folder in a terminal:

```bash
# Run the US tons to imperial tons table
python us_tons_to_imperial_tons.py

# Run the FSA monitor
python fsa_monitor.py
```

On some systems you may need:

```bash
python3 us_tons_to_imperial_tons.py
python3 fsa_monitor.py
```

---

## How to Test

### 1. US Tons to Imperial Tons (`us_tons_to_imperial_tons.py`)

**Valid input**

- When prompted, enter **positive whole numbers** for start, stop, and step.
- Example: start `1`, stop `11`, step `2` → table rows for 1, 3, 5, 7, 9 (stop is exclusive).

**Invalid input (validation)**

- Try empty input (just Enter), decimals, or zero/negative numbers. You should see *"Please enter a positive whole number."* and be prompted again until you enter a valid value.

**Quick check**

- Start: `1`, Stop: `6`, Step: `1`
- You should see 5 rows (1–5) with US tons centered and imperial tons with 3 decimals, right-aligned. First row: 1 → 0.893 imperial tons.

### 2. FSA Monitor (`fsa_monitor.py`)

**At contribution**

- Contribution: `1000`
- Expenditures: `400`, `300`, `300`, then `0`
- Expected: 3 expenditures, total $1000, message *"at your total FSA contribution"*.

**Below contribution**

- Contribution: `2000`
- Expenditures: `500`, `500`, then `0`
- Expected: 2 expenditures, total $1000, message *"below your total FSA contribution"*.

**Above contribution**

- Contribution: `500`
- Expenditures: `200`, `200`, `200`, then `0`
- Expected: 3 expenditures, total $600, message *"above your total FSA contribution"*.

**No expenditures**

- Contribution: `1000`, then `0` immediately
- Expected: 0 expenditures, $0 total, message *"below your total FSA contribution"*.

---

## GitHub Repo Name Suggestions

- **`python-tons-converter-fsa-monitor`** — Describes both programs.
- **`tons-converter-and-fsa-tracker`** — Short and clear.
- **`python-converter-fsa`** — Minimal and generic.

Pick one that fits how you name your other repos (e.g. `username/python-tons-converter-fsa-monitor`).

---

## Pushing to GitHub

1. Create a new repository on GitHub (no need to add a README if you already have one locally).
2. In your project folder:

   ```bash
   git init
   git add .
   git commit -m "Add US tons converter and FSA monitor with pseudocode"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main
   ```

3. Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your GitHub username and chosen repo name.
