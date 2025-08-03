from alembic.config import Config
import pymongo

def get_mongo_url():
    alembic_cfg = Config("alembic.ini")
    return alembic_cfg.get_section_option("mongo", "url")

def get_tenant_schemas(mongo_url=None):
    if mongo_url is None:
        mongo_url = get_mongo_url()
        if not mongo_url:
            raise ValueError("MONGO_URL not found in alembic.ini")

    client = pymongo.MongoClient(mongo_url)
    db = client.get_default_database()
    collection = db["cor_tenants"]
    codes = collection.distinct("code")
    client.close()

    schemas = ['public']
    for code in codes:
        cleaned = code.strip().lower()
        if cleaned and cleaned != 'public':
            schemas.append(cleaned)

    return sorted(set(schemas))