# Afficionado Coffee Roasters — Interactive Sales Analytics Dashboard

## Included
- `app.py` — Streamlit dashboard
- `requirements.txt` — Python dependencies
- `data/coffee-shop-sales-revenue.csv` — transaction dataset

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (recommended).
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the dashboard:

   ```bash
   streamlit run app.py
   ```

The app expects a pipe-delimited CSV (`|`) at `data/coffee-shop-sales-revenue.csv`.
You can also upload a compatible pipe-delimited CSV using the sidebar uploader.

## Dashboard features
- Date, store, category, weekday and hour filters
- Revenue, transaction and quantity measures
- KPI cards
- Daily and monthly trends with a 7-day revenue moving average
- Weekday performance and normalized weekday/weekend comparison
- Hourly demand and store-by-hour heatmap
- Store performance comparison
- Product category and product type rankings
- Filtered transaction table and CSV export

## Data definitions
Revenue is calculated as `transaction_qty * unit_price`.
Transaction count uses distinct `transaction_id` values.
Average daily values divide totals by the number of distinct active dates in the filtered data.

## Notes
The supplied dataset covers January–June 2023. The dashboard does not invent or fill July–December observations.

## Visual theme
The dashboard uses an Afficionado-inspired specialty-coffee palette:
- Forest green (`#244638`) for primary branding and interactive controls
- Warm cream (`#F4EFE5`) for the main canvas
- Sand beige (`#E7DFD1`) for the sidebar and supporting panels
- Espresso brown (`#30251E`) for readable text
- Copper (`#A9653D`) and sage (`#78927B`) for chart accents

The Streamlit theme is configured in `.streamlit/config.toml`; component-level styling is applied in `app.py` to maintain strong contrast across filters, KPI cards, headings, tables and controls.
