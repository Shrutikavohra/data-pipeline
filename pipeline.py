from prefect import flow, task
import ingestion
import quality_checks
from sqlalchemy import create_engine

engine = create_engine("postgresql://admin:admin@localhost:5432/analytics")

@task
def ingest():
    ingestion.load()

@task
def transform():
    with open("transform.sql") as f:
        sql = f.read()
    conn = engine.connect()
    conn.execute(sql)
    conn.close()

@task
def quality():
    quality_checks.run_checks()

@flow
def pipeline():
    ingest()
    transform()
    quality()

if __name__ == "__main__":
    pipeline()