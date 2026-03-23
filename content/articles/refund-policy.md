---
title: Refund Processing for Billing Issues
tags: [billing, refund, finance, customer-service]
category: Finance & Billing
audience: [agent]
last_updated: 2026-03-15
source: Finance Operations
related_articles: [refund-eligibility.yaml]
---

## Goal

Process a refund request accurately and within SLA.

## Steps

1. **Verify eligibility**  
   - Use the decision tree `refund-eligibility.yaml` to check if the request qualifies.

2. **Locate the transaction**  
   - In the Billing System (Salesforce), find the invoice by number or customer ID.

3. **Calculate refund amount**  
   - Confirm the amount matches the overpayment or returned service.  
   - Apply taxes correctly (VAT is non‑refundable unless required by law).

4. **Submit refund**  
   - Click “Process Refund”.  
   - Select payment method (original method if within 30 days, otherwise check).

5. **Document**  
   - Add case notes with refund reference number.  
   - Notify customer via email.

## Exceptions

- **Partial refunds**: Requires manager approval.  
- **Refund > 10,000 SAR**: Escalate to finance team.

## Quality Assurance

- Refund must be processed within 3 business days.  
- Monthly QA audits check for accurate reason codes.