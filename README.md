# Earthquake Monitor

A simple Python tool that fetches **live earthquake data** from the USGS Earthquake API and lists recent earthquakes near Pakistan and surrounding regions.

## What it does

- Queries the free USGS FDSN Event Web Service for earthquakes in a bounding box covering Pakistan (and nearby areas of Afghanistan, Iran, India, etc.)
- Shows magnitude, place, time (UTC), and depth
- Supports command-line options to change the look-back period and minimum magnitude
- Uses only the `requests` library — no API key required

## Requirements

- Python 3.8+
- `requests` library

## Installation

```bash
# Clone the repository
git clone https://github.com/shahzaibswe/earthquake-monitor.git
cd earthquake-monitor

# (Optional) create a virtual environment
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Default: last 14 days, magnitude >= 3.0
python earthquake_monitor.py

# Last 7 days, only magnitude 4.0 and above
python earthquake_monitor.py --days 7 --min-mag 4.0

# Last 30 days, magnitude >= 2.5
python earthquake_monitor.py --days 30 --min-mag 2.5
```

## Sample Output

```
============================================================
  EARTHQUAKE MONITOR - Pakistan & Nearby Region
============================================================
Searching for earthquakes (M >= 3.0) in the last 14 days...
Region: lat 23.0-38.0, lon 60.0-80.0

Found 5 earthquake(s):

 1. Magnitude 4
    Place : 77 km NNW of Bela, Pakistan
    Time  : 2026-12-12 14:22 UTC
    Depth : 10.0 km

 2. Magnitude 4.3
    Place : 56 km SW of Ashkāsham, Afghanistan
    Time  : 2026-12-11 11:15 UTC
    Depth : 10.0 km

 3. Magnitude 4.2
    Place : 70 km N of Khandūd, Afghanistan
    Time  : 2026-12-08 10:30 UTC
    Depth : 10.0 km

============================================================
Data source: USGS Earthquake Hazards Program
https://earthquake.usgs.gov/
============================================================
```

*(Actual numbers and times will vary because the data is live.)*

## API Used

- **USGS Earthquake Catalog** (FDSN Event Web Service)
- Documentation: https://earthquake.usgs.gov/fdsnws/event/1/
- No API key required. Public domain data.

## Project Structure

```
earthquake-monitor/
├── earthquake_monitor.py   # Main script
├── requirements.txt        # Dependencies
├── .gitignore
└── README.md
```

## License

This project is free to use for educational purposes.
