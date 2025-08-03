from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from fastapi import Request, HTTPException
import re
import os

from app.utils import migration_utils
from app.schemas.base_response import BaseResponse

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db(request: Request):
    host = request.headers.get("host", "")
    subdomain_match = re.match(r"^([a-zA-Z0-9_-]+)\.", host)
    tenant = subdomain_match.group(1) if subdomain_match else None
    tenant = tenant or request.headers.get("X-Tenant")

    if not tenant:
        raise HTTPException(status_code=400, detail="Tenant is required either via subdomain or X-Tenant header.")

    tenants = migration_utils.get_tenant_schemas(os.getenv("MONGO_URL"))

    if tenant not in tenants:
        raise HTTPException(status_code=404, detail="Tenant '{tenant}' not found in the system.")

    db = SessionLocal()
    try:
        db.execute(text(f"SET search_path TO {tenant.lower()}"))
        yield db
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()
