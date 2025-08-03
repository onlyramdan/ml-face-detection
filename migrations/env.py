import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from logging.config import fileConfig
from sqlalchemy import create_engine, text
from alembic import context
from app.utils.migration_utils import get_tenant_schemas

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

db_url = config.get_main_option("sqlalchemy.url")

if not db_url:
    raise ValueError("sqlalchemy.url not found in alembic.ini")

engine = create_engine(db_url)

def run_migrations():
    schemas = get_tenant_schemas()
    print("Schemas to create:", schemas)

    # Step 1: create all schemas if not exist
    with engine.begin() as conn:
        for schema in schemas:
            print(f"Creating schema: {schema}")
            conn.execute(text(f'CREATE SCHEMA IF NOT EXISTS "{schema}"'))

    # Step 2: run migration for each schema
    for schema in schemas:
        with engine.connect() as conn:
            context.configure(
                connection=conn,
                version_table='alembic_version',
                version_table_schema=schema,
                include_schemas=False,
                target_metadata=None,
            )

            with context.begin_transaction():
                conn.execute(text(f'SET search_path TO "{schema}", public'))
                context.run_migrations()
                print(f"Migrated schema: {schema}")


run_migrations()