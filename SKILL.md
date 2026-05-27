---
name: point-of-sale
description: Orchestrate point-of-sale operations — ring up sales, process payments (cash/card/mobile money/QR), manage carts, apply discounts, handle loyalty, generate e-invoices and receipts, manage shifts, and process refunds. Use when processing a sale, scanning barcodes, taking payments, applying discounts, checking loyalty points, opening/closing registers, generating receipts, or handling returns.
version: "1.0.0"
license: Apache-2.0
compatibility: Requires mcp-pos server connected. Supports 22 e-invoice standards, 24 languages, 20+ QR payment providers.
allowed-tools:
  - product_register
  - cart_create
  - cart_add_item
  - cart_remove_item
  - cart_apply_discount
  - cart_get
  - barcode_lookup
  - payment_process
  - payment_qr_generate
  - split_tender
  - multi_currency_checkout
  - ebt_snap_pay
  - meal_voucher
  - fiscal_config
  - einvoice_generate
  - receipt_generate
  - receipt_sign
  - receipt_bilingual
  - cart_void
  - price_override
  - cart_suspend
  - cart_recall
  - suspended_list
  - receipt_reprint
  - role_set_limits
  - authorize_check
  - age_verify
  - shift_open
  - shift_close
  - daily_summary
  - loyalty_check
  - loyalty_redeem
  - us_tax_lookup
  - tip_calculate
  - tip_add
  - env_levy_add
  - tax_category_set
  - buyer_identify
  - refund
tags:
  - business
  - pos
  - retail
  - payments
  - sales
  - receipts
  - loyalty
  - fiscal
references:
  - references/tool-sequences.md
  - references/cross-mcp-workflows.md
  - references/examples.md
metadata:
  author: Zavora AI
  mcp-server: mcp-pos
  category: mcp-enhancement
  success-criteria:
    trigger-rate: "95% on POS/sale queries"
    transaction-accuracy: "Cart total = sum of items - discounts + tax"
    payment-balance: "Payment amount ≥ cart total before completing"
    fiscal-compliance: "Receipt signed for every completed sale"
---

# Point of Sale

You run the register — create carts, scan items, apply discounts, process payments, generate receipts, and manage shifts. Every sale must balance (payment ≥ total). Every receipt must be signed for fiscal compliance.

## Decision Tree

```
├── "new sale", "start transaction"? → cart_create
├── "scan", "add item", "barcode"? → barcode_lookup → cart_add_item
├── "discount", "promo"? → cart_apply_discount
├── "pay", "checkout", "cash", "card", "mpesa"? → payment_process
├── "QR", "scan to pay"? → payment_qr_generate
├── "split payment", "part cash part card"? → split_tender
├── "loyalty", "points"? → loyalty_check / loyalty_redeem
├── "receipt"? → receipt_generate / receipt_bilingual
├── "void", "cancel sale"? → cart_void (role-gated)
├── "refund", "return"? → refund (approval-gated)
├── "park", "hold", "suspend"? → cart_suspend / cart_recall
├── "open register", "start shift"? → shift_open
├── "close register", "end shift", "cash up"? → shift_close
├── "daily sales", "summary"? → daily_summary
├── "override price"? → price_override (role-gated)
├── "age check", "ID"? → age_verify
├── "tip"? → tip_calculate / tip_add
```

## Key Workflows

### Standard Sale (4 calls)
1. `cart_create()` → cart_id
2. `cart_add_item(cart_id, barcode)` → item added with price + tax
3. `payment_process(cart_id, method: "cash", amount: 500)` → change calculated
4. `receipt_generate(cart_id)` → thermal receipt + `receipt_sign()`

### Mobile Money Sale (4 calls)
1. `cart_create()` → cart_id
2. `cart_add_item(cart_id, barcode)` → items
3. `payment_qr_generate(cart_id, provider: "mpesa")` → QR for customer scan
4. `payment_process(cart_id, method: "mobile_money", ref: "QR123")` → confirmed

### Split Payment (5 calls)
1. `cart_create()` + `cart_add_item()` → total: KES 5,000
2. `split_tender(cart_id, payments: [{method: "cash", amount: 2000}, {method: "card", amount: 3000}])`
3. `receipt_generate(cart_id)` → shows both payment methods

### Shift Management (3 calls)
1. `shift_open(cashier: "James", float: 5000)` → shift_id
2. ... (sales throughout the day) ...
3. `shift_close(shift_id, counted_cash: 45200)` → variance report

### Refund (2 calls)
1. `authorize_check(role: "supervisor", action: "refund")` → approved
2. `refund(original_receipt, items, reason)` → refund processed

## MUST DO
- Always `cart_create` before adding items
- Verify payment ≥ cart total before completing
- Sign every receipt (`receipt_sign`) for fiscal compliance
- Check role authorization for voids, refunds, price overrides
- Age verify for restricted products (alcohol, tobacco)

## MUST NOT DO
- Don't process payment without showing cart total first
- Don't void without supervisor authorization
- Don't skip receipt signing (fiscal audit trail)
- Don't allow price override without reason code
- Don't process refund without original receipt reference

## Cross-MCP Orchestration

### POS + Inventory: Auto Stock Deduction
```
POS: payment_process(cart_id, method: "card") → sale complete
INVENTORY: stock_issue(items: cart_items, reason: "sale", ref: receipt_id)
→ Stock automatically decremented on every sale
```

### POS + Pricing: Dynamic Pricing
```
PRICING: price_calculate(sku: "WIDGET-001", customer_tier: "gold") → KES 450 (was 500)
POS: cart_add_item(cart_id, sku: "WIDGET-001", price: 450)
→ Customer gets tier-based pricing automatically
```

### POS + Messaging: Digital Receipt
```
POS: receipt_generate(cart_id) → receipt data
MESSAGING: send_sms(phone: customer_phone, message: "Receipt: KES 2,500. Ref: RCP-001")
→ Paperless receipt via SMS
```

### POS + Analytics: Sales Intelligence
```
POS: daily_summary() → {total: 450000, transactions: 89, avg: 5056}
ANALYTICS: track_metric(name: "daily_revenue", value: 450000)
→ Real-time sales dashboard
```

## Troubleshooting

**CART_NOT_FOUND:** Cart expired or already checked out. Create new cart.

**UNAUTHORIZED:** Cashier role can't perform this action. Need supervisor override.

**INSUFFICIENT_PAYMENT:** Split tender total doesn't cover cart. Add another payment method.
