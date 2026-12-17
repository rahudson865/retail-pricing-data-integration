SELECT type, COUNT(*) AS records, AVG(average_price) AS mean_price FROM primary_prices GROUP BY type;
SELECT substr(date,1,7) AS month, type, AVG(average_price) AS mean_price FROM primary_prices GROUP BY month,type ORDER BY month,type;
SELECT region, AVG(average_price) AS mean_price FROM primary_prices GROUP BY region ORDER BY mean_price DESC LIMIT 10;
SELECT p.date,p.region,p.type,p.average_price AS primary_price,s.average_price AS secondary_price FROM primary_prices p JOIN secondary_prices s USING(date,region,type);
