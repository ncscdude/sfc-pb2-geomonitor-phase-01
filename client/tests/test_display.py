"""Tests for display formatting functions.

This file is intentionally empty — you'll write these tests yourself!

Write tests for:
  - format_earthquake(): Does it return a readable string with the right info?
  - display_earthquakes(): Does it handle empty lists? Non-empty lists?

See test_usgs_client.py for examples of how to structure your tests.
"""


from display import format_earthquake, display_earthquakes

QUAKE = {
    "id": "us7000m4wl",
    "magnitude": 7.5,
    "place": "18 km SW of Suzu, Japan",
    "time": "2024-01-01 07:10 UTC",
    "longitude": 136.85,
    "latitude": 37.29,
    "url": "https://earthquake.usgs.gov/earthquakes/eventpage/us7000m4wl",
}


def test_format_includes_magnitude():
    result = format_earthquake(QUAKE)
    assert "7.5" in result

def test_format_includes_place():
    result = format_earthquake(QUAKE)
    assert "Suzu, Japan" in result


def test_format_includes_time():
    result = format_earthquake(QUAKE)
    assert "2024-01-01 07:10 UTC" in result

def test_format_handles_missing_fields():
    result = format_earthquake({"id": "x"})
    assert isinstance(result, str)

def test_display_empty_list_says_no_results(capsys):
    display_earthquakes([])
    out = capsys.readouterr().out
    assert "No earthquakes" in out

def test_display_shows_count_and_each_quake(capsys):
    display_earthquakes([QUAKE, QUAKE])
    out = capsys.readouterr().out
    assert "2 earthquakes" in out
    assert out.count("Suzu, Japan") == 2