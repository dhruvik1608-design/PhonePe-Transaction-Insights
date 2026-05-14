# PhonePe Transaction Insights

## Project Overview
This project is an interactive data visualization dashboard built using Streamlit, Python, and SQL. It analyzes transaction, user, and insurance data from the official PhonePe Pulse dataset to provide actionable insights into digital payment trends across India.

## Features
- **Geographical Analysis**: Interactive choropleth maps showing transaction distribution at the state level.
- **Payment Performance**: Breakdown of transactions by category (Merchant, P2P, Recharge, etc.).
- **User Engagement**: Analysis of user registration trends and device brand preferences.
- **Insurance Insights**: Monitoring insurance transaction counts and amounts.
- **Top Performers**: Identification of top states, districts, and pincodes based on various metrics.

## Tech Stack
- **Language**: Python
- **Database**: SQLite
- **Visualization**: Plotly, Streamlit
- **Data Source**: PhonePe Pulse (GitHub)

## Installation & Usage

1. **Clone the project**:
   ```bash
   git clone <repository-url>
   ```

2. **Install Dependencies**:
   ```bash
   pip install streamlit pandas plotly requests
   ```

3. **Run ETL Process**:
   *Note: This will clone the Pulse repo and populate the database.*
   ```bash
   python database.py
   python etl.py
   ```

4. **Launch Dashboard**:
   ```bash
   streamlit run app.py
   ```

## Project Structure
- `app.py`: Main Streamlit application script.
- `database.py`: SQL schema definition and connection logic.
- `etl.py`: Script to extract data from JSON files and load into SQL.
- `pulse_data/`: Cloned repository containing raw JSON data.
- `phonepe_insights.db`: SQLite database file (generated after ETL).

## Insights Generation
- **Market Dominance**: Identified which states lead in transaction volume.
- **User Preferences**: Tracked the most popular device brands used for PhonePe.
- **Transaction Shifts**: Observed trends in payment categories over time (e.g., rise in Merchant payments).
