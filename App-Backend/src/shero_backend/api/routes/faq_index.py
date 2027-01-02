"""Admin endpoint for direct FAQ ingestion."""

from typing import Annotated
from pathlib import Path

from fastapi import APIRouter, Body, Depends, HTTPException

from shero_backend.api.routes.admin import current_admin
from shero_backend.api.routes.auth import AuthContext
from shero_backend.config.settings import FAQ_CSV_PATH
from shero_backend.rag.ingestion.faq_pipeline import ingest_faq

router = APIRouter(prefix="/admin/faq-index", tags=["FAQ index"]) #tags=["FAQ index"]: Groups endpoints in FastAPI's Swagger UI (/docs).

# accepts CSV text directly from the request
@router.post("")  #POST/admin/faq-index
def ingest_faq_csv(
                    csv_content: Annotated[str, Body(media_type="text/csv")],
                    auth: Annotated[AuthContext, Depends(current_admin)]
                    ) -> dict:    #A dictionary serialized into JSON for HTTP response
    """Validate, embed, and immediately replace the shared FAQ index."""
    if not csv_content.strip() or len(csv_content.encode("utf-8")) > 2_000_000:
        raise HTTPException(422, "Provide a nonempty CSV under 2 MB")
    try:
        return ingest_faq(csv_content)
    except ValueError as exc:    # (e.g., missing columns or invalid records)
        raise HTTPException(422, str(exc)) from exc

#  reads the configured FAQ CSV file from disk
@router.post("/reingest") # POST /admin/faq-index/reingest
def reingest_faq_csv(auth: Annotated[AuthContext, Depends(current_admin)]) -> dict:
    """Rebuild the shared FAQ index from the backend's configured faq.csv."""
    try:
        csv_content = Path(FAQ_CSV_PATH).read_text(encoding="utf-8-sig")
    except OSError as exc:  #missing file, permission denied
        raise HTTPException(500, "Configured FAQ CSV could not be read") from exc
    if not csv_content.strip() or len(csv_content.encode("utf-8")) > 2_000_000:
        raise HTTPException(422, "Configured FAQ CSV must be nonempty and under 2 MB")
    try:
        return ingest_faq(csv_content)
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc
