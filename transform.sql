CREATE TABLE IF NOT EXISTS dim_users AS
SELECT DISTINCT user_id, email, country, created_at
FROM raw_users
WHERE user_id IS NOT NULL;

CREATE TABLE IF NOT EXISTS dim_accounts AS
SELECT DISTINCT account_id, user_id, plan_name, status
FROM raw_accounts;

CREATE TABLE IF NOT EXISTS fact_events AS
SELECT DISTINCT
    event_id,
    user_id,
    event_type,
    event_time::timestamp
FROM raw_events
WHERE user_id IS NOT NULL
  AND event_type IN ('click', 'view');

CREATE TABLE IF NOT EXISTS fact_payments AS
SELECT *
FROM raw_payments;

CREATE TABLE IF NOT EXISTS agg_daily_product_usage AS
SELECT
    DATE(event_time) AS day,
    COUNT(*) AS total_events
FROM fact_events
GROUP BY day;
SELECT DATE(event_time), COUNT(DISTINCT user_id)
FROM fact_events
GROUP BY 1;

SELECT event_type, COUNT(*) FROM fact_events GROUP BY 1;

SELECT 
  DATE(payment_date),
  AVG(CASE WHEN payment_status='success' THEN 1 ELSE 0 END)
FROM fact_payments
GROUP BY 1;

SELECT account_id, SUM(amount) as revenue
FROM fact_payments
GROUP BY account_id
ORDER BY revenue DESC
LIMIT 10;