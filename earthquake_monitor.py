#!/usr/bin/env python3
"""
Earthquake Monitor - Lists recent earthquakes near Pakistan
using the USGS Earthquake API (live data).

Usage:
    python earthquake_monitor.py
    python earthquake_monitor.py --days 7 --min-mag 4.0
"""

import argparse
import requests
from datetime import datetime, timedelta, timezone


# Bounding box roughly covering Pakistan and nearby regions
MIN_LAT = 23.0
MAX_LAT = 38.0
MIN_LON = 60.0
MAX_LON = 80.0


def fetch_earthquakes(days_back: int = 14, min_magnitude: float = 3.0):
    """Fetch recent earthquakes in the Pakistan region from USGS."""
    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(days=days_back)

    params = {
        "format": "geojson",
        "starttime": start_time.strftime("%Y-%m-%d"),
        "endtime": end_time.strftime("%Y-%m-%d"),
        "minlatitude": MIN_LAT,
        "maxlatitude": MAX_LAT,
        "minlongitude": MIN_LON,
        "maxlongitude": MAX_LON,
        "minmagnitude": min_magnitude,
        "orderby": "time",
        "limit": 50,
    }

    url = "https://earthquake.usgs.gov/fdsnws/event/1/query"
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def format_time(timestamp_ms) -> str:
    """Convert USGS millisecond timestamp to readable UTC string."""
    if timestamp_ms is None:
        return "Unknown"
    try:
        ts = timestamp_ms / 1000
        dt = datetime.fromtimestamp(ts, tz=timezone.utc)
        return dt.strftime("%Y-%m-%d %H:%M UTC")
    except Exception:
        return str(timestamp_ms)


def main():
    parser = argparse.ArgumentParser(
        description="List recent earthquakes near Pakistan using live USGS data."
    )
    parser.add_argument(
        "--days",
        type=int,
        default=14,
        help="Number of days to look back (default: 14)",
    )
    parser.add_argument(
        "--min-mag",
        type=float,
        default=3.0,
        help="Minimum magnitude to include (default: 3.0)",
    )
    args = parser.parse_args()

    print("=" * 60)
    print("  EARTHQUAKE MONITOR - Pakistan & Nearby Region")
    print("=" * 60)
    print(f"Searching for earthquakes (M >= {args.min_mag}) in the last {args.days} days...")
    print(f"Region: lat {MIN_LAT}-{MAX_LAT}, lon {MIN_LON}-{MAX_LON}")
    print()

    try:
        data = fetch_earthquakes(days_back=args.days, min_magnitude=args.min_mag)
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
        time_str = format_time(props.get("time"))

        coords = feature.get("geometry", {}).get("coordinates", [None, None, None])
        depth = coords[2] if len(coords) > 2 else None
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
