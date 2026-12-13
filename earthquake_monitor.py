#!/usr/bin/env python3
"""
Earthquake Monitor - Lists recent earthquakes near Pakistan
using the USGS Earthquake API.
"""

import requests
from datetime import datetime, timedelta, timezone


# Bounding box roughly covering Pakistan and nearby regions
# (includes Afghanistan border areas, parts of Iran, India, China, etc.)
MIN_LAT = 23.0
MAX_LAT = 38.0
MIN_LON = 60.0
MAX_LON = 80.0

MIN_MAGNITUDE = 3.0
DAYS_BACK = 14


def fetch_earthquakes():
    """Fetch recent earthquakes in the Pakistan region from USGS."""
    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(days=DAYS_BACK)

    params = {
        "format": "geojson",
        "starttime": start_time.strftime("%Y-%m-%d"),
        "endtime": end_time.strftime("%Y-%m-%d"),
        "minlatitude": MIN_LAT,
        "maxlatitude": MAX_LAT,
        "minlongitude": MIN_LON,
        "maxlongitude": MAX_LON,
        "minmagnitude": MIN_MAGNITUDE,
        "orderby": "time",
        "limit": 50,
    }

    url = "https://earthquake.usgs.gov/fdsnws/event/1/query"
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def format_time(iso_time: str) -> str:
    """Convert ISO time string to a readable local-friendly format."""
    try:
        dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
        return dt.strftime("%Y-%m-%d %H:%M UTC")
    except Exception:
        return iso_time


def main():
    print("=" * 60)
    print("  EARTHQUAKE MONITOR - Pakistan & Nearby Region")
    print("=" * 60)
    print(f"Searching for earthquakes (M >= {MIN_MAGNITUDE}) in the last {DAYS_BACK} days...")
    print(f"Region: lat {MIN_LAT}-{MAX_LAT}, lon {MIN_LON}-{MAX_LON}")
    print()

    try:
        data = fetch_earthquakes()
    except requests.RequestException as e:
        print(f"Error fetching data from USGS API: {e}")
        return

    features = data.get("features", [])
    if not features:
        print("No earthquakes found matching the criteria.")
        return

    print(f"Found {len(features)} earthquake(s):\n")

    for i, feature in enumerate(features, 1):
        props = feature.get("properties", {})
        mag = props.get("mag", "?")
        place = props.get("place", "Unknown location")
        time_str = format_time(props.get("time", "") / 1000 if isinstance(props.get("time"), (int, float)) else props.get("time", ""))
        # USGS time is in milliseconds since epoch
        if isinstance(props.get("time"), (int, float)):
            ts = props["time"] / 1000
            time_str = datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

        depth = feature.get("geometry", {}).get("coordinates", [None, None, None])[2]
        depth_str = f"{depth:.1f} km" if depth is not None else "Unknown"

        print(f"{i:2d}. Magnitude {mag}")
        print(f"    Place : {place}")
        print(f"    Time  : {time_str}")
        print(f"    Depth : {depth_str}")
        print()

    print("=" * 60)
    print("Data source: USGS Earthquake Hazards Program")
    print("https://earthquake.usgs.gov/")
    print("=" * 60)


if __name__ == "__main__":
    main()
