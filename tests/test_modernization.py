"""Regression checks for the local-only, no-hardware modernization."""
import json
import uuid

from django.contrib.auth import get_user_model
from django.db import models

from app.models import RecipeModel


def test_health_local_only(client):
    result = client.get("/healthz/")
    assert result.status_code == 200
    assert result.json() == {
        "mode": "simulation", "hardware": False, "cloud": False,
        "coordinator": "not started",
    }


def test_login_and_api_auth(client):
    assert client.get("/accounts/login/").status_code == 200
    assert client.get("/api/recipe/").status_code == 403
    user = get_user_model().objects.create_user(username="test-viewer", password="temporary-test")
    client.force_login(user)
    assert client.get("/api/recipe/").status_code == 200
    assert client.post("/api/recipe/").status_code == 403


def test_native_json_preserves_recipe_payload():
    assert isinstance(RecipeModel._meta.get_field("json"), models.JSONField)
    source = json.dumps({"uuid": str(uuid.uuid4()), "name": "Test recipe", "version": "1.0"})
    recipe = RecipeModel.objects.create(json=source)
    recipe.refresh_from_db()
    assert recipe.json == source
    assert recipe.name == "Test recipe"


def test_disabled_host_and_cloud_actions(admin_client):
    for path in ("/api/network/joinwifi/", "/api/network/deletewifis/", "/api/iot/register/"):
        assert admin_client.post(path).status_code == 409
    assert admin_client.get("/api/upgrade/check/").status_code == 409
    assert admin_client.get("/api/upgrade/upgrade/").status_code == 409
