def test_get_settings(client):
    response = client.get("/api/settings")
    assert response.status_code == 200
    data = response.json()
    assert data["map_tile_provider"] == "CartoDB Dark Matter"
    assert data["telemetry_refresh_interval_sec"] >= 1
    assert 1 <= data["understaffing_threshold_pct"] <= 100


def test_update_settings_valid(client):
    original = client.get("/api/settings").json()
    payload = {
        "map_tile_provider": "OpenStreetMap Standard",
        "telemetry_refresh_interval_sec": 60,
        "s3_bucket_name": "geopulse-retail-telemetry-prod",
        "aws_region": "us-east-1",
        "webhook_url": "https://hooks.slack.com/services/GEOPULSE/ALERTS/DEPLOY",
        "understaffing_threshold_pct": 40,
        "cannibalization_threshold_pct": 20,
    }
    try:
        response = client.post("/api/settings", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        assert data["settings"]["telemetry_refresh_interval_sec"] == 60
        assert data["settings"]["understaffing_threshold_pct"] == 40
    finally:
        client.post("/api/settings", json=original)


def test_update_settings_rejects_out_of_range_thresholds(client):
    payload = {
        "map_tile_provider": "CartoDB Dark Matter",
        "telemetry_refresh_interval_sec": 30,
        "s3_bucket_name": "geopulse-retail-telemetry-prod",
        "aws_region": "us-east-1",
        "webhook_url": "https://hooks.slack.com/services/GEOPULSE/ALERTS/DEPLOY",
        "understaffing_threshold_pct": 150,
        "cannibalization_threshold_pct": 0,
    }
    response = client.post("/api/settings", json=payload)
    assert response.status_code == 422
