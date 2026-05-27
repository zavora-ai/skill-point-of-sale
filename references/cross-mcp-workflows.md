# POS Cross-MCP Workflows

## POS + Inventory: Auto Stock Deduction on Sale
```
POS: payment_process(cart_id) → sale complete, items: [{sku: "BRD-001", qty: 1}]
INVENTORY: stock_issue(sku: "BRD-001", qty: 1, reason: "sale", ref: receipt_id)
```

## POS + Inventory: Auto Restock on Refund
```
POS: refund(receipt_id, items: [{sku: "BRD-001", qty: 1}])
INVENTORY: stock_receive(sku: "BRD-001", qty: 1, reason: "return", ref: refund_id)
```

## POS + Pricing: Dynamic Tier Pricing
```
PRICING: price_calculate(sku, customer_tier: "gold") → discounted price
POS: cart_add_item(cart_id, sku, price: calculated_price)
```

## POS + Messaging: Digital Receipt
```
POS: receipt_generate(cart_id) → receipt data
MESSAGING: send_sms(phone, message: "Receipt KES 2,500. Ref: RCP-001")
```

## POS + Analytics: Real-Time Dashboard
```
POS: daily_summary() → {total: 450000, transactions: 89}
ANALYTICS: track_metric("daily_revenue", 450000)
```

## POS + Workflow: Refund Approval
```
POS: authorize_check(role: "cashier", action: "refund") → denied
WORKFLOW: request_approval(type: "refund", amount: 5000, approver: "supervisor")
→ Supervisor approves
POS: refund(receipt_id, items, reason: "defective")
```
