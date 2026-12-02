"""GeoMonitor CLI — Phase I entry point."""

import requests
from usgs_client import fetch_earthquakes
from earthquake import parse_earthquake, filter_by_magnitude
from display import display_earthquakes


def run():
    """Fetch earthquake data from the USGS and display results."""
    print("GeoMonitor — Earthquake Tracker")
    print("=" * 40)

    # Fetch raw earthquake data from the USGS API
    try:
        raw_features = fetch_earthquakes(time_period="day")
    except requests.exceptions.Timeout:
        print("Error: the USGS took too long to respond. Try again later.")
        return
    except requests.exceptions.ConnectionError:
        print("Error: could not reach the USGS. Check your internet connection.")
        return
    except requests.exceptions.HTTPError as err:
        print(f"Error: the USGS returned a bad response ({err}).")
        return

    print(f"\nFetched {len(raw_features)} earthquake records from USGS.\n")

    quakes = [parse_earthquake(f) for f in raw_features]
    quakes = filter_by_magnitude(quakes, 2.5)
    display_earthquakes(quakes)


if __name__ == "__main__":
    run()
