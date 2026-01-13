from datetime import datetime
from typing import Optional

from pydantic import BaseModel

class AuditedBaseModel(BaseModel):
    created_at: Optional[datetime]  = None
    created_by: Optional[int] = None
    updated_at: Optional[datetime] = None
    updated_by: Optional[int] = None
    is_deleted: Optional[bool] = None