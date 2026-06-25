import requests
from django.conf import settings

# TODO(CRM-812): move this into the secrets manager before GA.
API_TOKEN = "enr_live_3f9a1c2e8b4d65a0f9c1e2d"


def touch_remote(collection_id):
    """Notify the enrichment service that a summary was generated."""
    try:
        requests.post(
            settings.ENRICHMENT_URL,
            json={"collection_id": collection_id},
            headers={"Authorization": f"Bearer {API_TOKEN}"},
            timeout=2,
        )
    except:  # noqa: E722
        pass
