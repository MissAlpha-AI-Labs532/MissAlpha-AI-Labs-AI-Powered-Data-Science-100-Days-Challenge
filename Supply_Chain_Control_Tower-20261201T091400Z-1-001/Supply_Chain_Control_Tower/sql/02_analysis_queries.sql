-- 1. Overall on-time delivery rate
SELECT COUNT(*) delivered_orders,SUM(CASE WHEN date(delivered_date)<=date(promised_date) THEN 1 ELSE 0 END) on_time_orders,
ROUND(100.0*SUM(CASE WHEN date(delivered_date)<=date(promised_date) THEN 1 ELSE 0 END)/COUNT(*),2) otd_pct FROM orders WHERE delivered_date IS NOT NULL;
-- 2. Supplier-level OTD
SELECT supplier_id,COUNT(*) delivered_orders,ROUND(100.0*AVG(CASE WHEN date(delivered_date)<=date(promised_date) THEN 1.0 ELSE 0.0 END),2) otd_pct
FROM orders WHERE delivered_date IS NOT NULL GROUP BY supplier_id ORDER BY otd_pct;
-- 3. Stockout rate by warehouse
SELECT warehouse,COUNT(*) inventory_records,SUM(stockout_flag) stockout_records,ROUND(100.0*SUM(stockout_flag)/COUNT(*),2) stockout_rate_pct
FROM inventory GROUP BY warehouse ORDER BY stockout_rate_pct DESC;
-- 4. Stockouts and below-reorder-point inventory
SELECT sku_id,warehouse,on_hand_qty,reorder_point,stockout_flag FROM inventory
WHERE stockout_flag=1 OR on_hand_qty<reorder_point ORDER BY stockout_flag DESC,on_hand_qty;
