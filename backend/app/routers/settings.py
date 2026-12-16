from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/settings", tags=["Settings"])

class SystemSettings(BaseModel):
    map_tile_provider: str = "CartoDB Dark Matter"
    telemetry_refresh_interval_sec: int = Field(default=30, ge=1, le=3600)
    s3_bucket_name: str = "geopulse-retail-telemetry-prod"
    aws_region: str = "us-east-1"
    webhook_url: str = "https://hooks.slack.com/services/GEOPULSE/ALERTS/DEPLOY"
    understaffing_threshold_pct: int = Field(default=35, ge=1, le=100)
    cannibalization_threshold_pct: int = Field(default=15, ge=1, le=100)

# In-memory settings state
CURRENT_SETTINGS = SystemSettings()

@router.get("")
def get_settings():
    return CURRENT_SETTINGS

@router.post("")
def update_settings(settings: SystemSettings):
    global CURRENT_SETTINGS
    CURRENT_SETTINGS = settings
    return {"status": "success", "settings": CURRENT_SETTINGS}

