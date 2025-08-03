# app/utils/dependencies.py
from fastapi import Header, HTTPException
from typing import Optional

def get_tenant_header(x_tenant: Optional[str] = Header(None)) -> str:
    if not x_tenant:
        raise HTTPException(status_code=400, detail="Missing X-Tenant header")
    return x_tenant
