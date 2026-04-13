from sqlalchemy import create_engine

engine = create_engine("postgresql://admin:admin@localhost:5432/analytics")

def run_checks():
    conn = engine.connect()

    result = conn.execute("SELECT COUNT(*) - COUNT(DISTINCT user_id) FROM dim_users;")
    if result.fetchone()[0] != 0:
        raise Exception("Duplicate user_id found!")

    result = conn.execute("SELECT COUNT(*) FROM fact_events WHERE user_id IS NULL;")
    if result.fetchone()[0] > 0:
        raise Exception("Null user_id in events!")

    print("All quality checks passed!")

    conn.close()