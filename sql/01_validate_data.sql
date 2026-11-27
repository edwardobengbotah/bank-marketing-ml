SELECT COUNT(*) AS row_count
FROM edward-bank-ml-portfolio.bank_marketing.raw_campaigns;
SELECT y, COUNT(*) AS customers,
  ROUND(100 * COUNT(*)/SUM(COUNT(*)) OVER(), 2) AS percentage
FROM edward-bank-ml-portfolio.bank_marketing.raw_campaigns
GROUP BY y
ORDER BY customers DESC;
--Subscription rate by previous campaign outcome
SELECT poutcome,
  COUNT(*) AS records,
  COUNTIF(y=TRUE) AS subscriptions,
  ROUND(100 * COUNTIF(y=TRUE)/COUNT(*), 2) AS subscription_rate
FROM edward-bank-ml-portfolio.bank_marketing.raw_campaigns
GROUP BY poutcome
ORDER BY subscription_rate DESC;
--Subscription rate by contact method
SELECT contact,
  COUNT(*) AS records,
  ROUND(100 * COUNTIF(y=TRUE)/COUNT(*), 2) AS subscription_rate
FROM edward-bank-ml-portfolio.bank_marketing.raw_campaigns
GROUP BY contact
ORDER BY subscription_rate DESC;
--Balance comparison by outcome
SELECT y,
  ROUND(AVG(balance), 2) AS average_balance,
  APPROX_QUANTILES(balance, 100)[OFFSET(50)] AS median_balance
FROM edward-bank-ml-portfolio.bank_marketing.raw_campaigns
GROUP BY y;