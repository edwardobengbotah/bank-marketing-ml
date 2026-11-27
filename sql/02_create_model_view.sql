--Leakage-safe modelling view
CREATE OR REPLACE VIEW edward-bank-ml-portfolio.bank_marketing.model_features AS
SELECT
  age, job, marital, education, 'default' AS default_status, balance, housing, loan, contact, day, month, campaign, pdays, previous, poutcome,
  CASE
      WHEN y=TRUE THEN 1
      ELSE 0
  END AS target
FROM edward-bank-ml-portfolio.bank_marketing.raw_campaigns;