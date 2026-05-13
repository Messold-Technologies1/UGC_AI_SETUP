"""Pipeline state for the Digital Assembly Line."""

from pydantic import BaseModel, Field


class UGCState(BaseModel):
    """Tracks a video job as it moves through ingestion, script, audio, and rendering."""

    source_url: str | None = Field(default=None, description="Source media URL")
    target_script: str | None = Field(default=None, description="Target narration or script text")
    audio_path: str | None = Field(default=None, description="Path to generated or extracted audio")
    current_step: str | None = Field(default=None, description="Current stage in the assembly pipeline")
