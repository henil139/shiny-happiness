from datetime import datetime
from typing import Optional

from pydantic import BaseModel

class AuditedBaseModel(BaseModel):
    created_at: Optional[datetime]
    created_by: Optional[int]
    updated_at: Optional[datetime]
    updated_by: Optional[int]
    is_deleted: Optional[bool]