-- 1. High amount (illustrative threshold INR 100,000)
SELECT * FROM transactions WHERE amount_inr >= 100000 ORDER BY amount_inr DESC;
-- 2. Night transactions (00:00-05:59)
SELECT * FROM transactions WHERE CAST(strftime('%H',transaction_ts) AS INTEGER) BETWEEN 0 AND 5;
-- 3. Customer activity in 2+ locations on the same date
SELECT customer_id,date(transaction_ts) txn_date,COUNT(DISTINCT location) location_count,GROUP_CONCAT(DISTINCT location) locations,COUNT(*) txn_count
FROM transactions GROUP BY customer_id,date(transaction_ts) HAVING COUNT(DISTINCT location)>=2;
-- 4. Potential structuring: 3+ same-day transactions from INR 8,000 to 9,999.99
SELECT customer_id,date(transaction_ts) txn_date,COUNT(*) txn_count,SUM(amount_inr) total_amount_inr
FROM transactions WHERE amount_inr BETWEEN 8000 AND 9999.99
GROUP BY customer_id,date(transaction_ts) HAVING COUNT(*)>=3;
