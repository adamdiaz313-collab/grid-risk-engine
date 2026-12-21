"""Exercise the fallback without network requests or a serialized model."""
import importlib.util
from pathlib import Path
from unittest.mock import patch

import requests


def test_offline_fallback(monkeypatch, tmp_path):
    monkeypatch.delenv("MODEL_URL", raising=False)
    monkeypatch.setenv("MODEL_PATH", str(tmp_path / "absent.pkl"))
    spec = importlib.util.spec_from_file_location("grid_demo", Path(__file__).with_name("main.py"))
    api = importlib.util.module_from_spec(spec)
    with patch.object(requests.sessions.Session, "request", side_effect=AssertionError("Unexpected network request")):
        spec.loader.exec_module(api)
        assert api.health_check()["model_loaded"] is False
        api.geocode_location = lambda _: {"state": "New York", "latitude": 40.8, "longitude": -74}
        api.get_live_weather = lambda *_: {
            "temperature_f": 72, "wind_mph": 28, "wind_gust_mph": 35, "precipitation_in": 0,
        }
        result = api.predict(api.PredictRequest(location_query="synthetic"))
        assert result["source"] == "formula fallback"
        assert result["storm_active"] is True
        assert 0 <= result["outage_probability"] <= 100
