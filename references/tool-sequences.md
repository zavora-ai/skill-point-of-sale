# POS Tool Sequences (38 tools)

## Cart Operations (9)
| Tool | Purpose |
|------|---------|
| `cart_create` | Start new sale |
| `cart_add_item` | Add item by barcode/SKU |
| `cart_remove_item` | Remove item |
| `cart_apply_discount` | % or fixed discount |
| `cart_get` | View cart + totals |
| `cart_void` | Cancel (role-gated) |
| `cart_suspend` | Park transaction |
| `cart_recall` | Recall parked cart |
| `suspended_list` | List parked carts |

## Payments (7)
| Tool | Purpose |
|------|---------|
| `payment_process` | Cash, card, mobile money |
| `payment_qr_generate` | QR code (20+ providers) |
| `split_tender` | Multiple payment methods |
| `multi_currency_checkout` | Foreign currency + FX |
| `ebt_snap_pay` | US food stamps |
| `meal_voucher` | French Ticket Restaurant |
| `refund` | Process return (approval-gated) |

## Products & Pricing (4)
| Tool | Purpose |
|------|---------|
| `product_register` | Register SKU + price + tax |
| `barcode_lookup` | Find product by barcode |
| `price_override` | Change price (role-gated) |
| `tip_calculate` / `tip_add` | Gratuity |

## Receipts & Fiscal (6)
| Tool | Purpose |
|------|---------|
| `receipt_generate` | Thermal printer format |
| `receipt_sign` | SHA-256 hash chain |
| `receipt_bilingual` | Dual-language (24 langs) |
| `receipt_reprint` | Marked as COPY |
| `einvoice_generate` | 22 e-invoice standards |
| `fiscal_config` | Country, PIN, device |

## Tax & Compliance (5)
| Tool | Purpose |
|------|---------|
| `us_tax_lookup` | 50 states + DC |
| `env_levy_add` | Plastic bag tax |
| `tax_category_set` | HSN/SAC codes (India) |
| `buyer_identify` | B2B GSTIN/TRN/PIN |
| `age_verify` | Block underage sales |

## Shift & Reporting (3)
| Tool | Purpose |
|------|---------|
| `shift_open` | Open register with float |
| `shift_close` | Cash reconciliation |
| `daily_summary` | Sales totals + breakdown |

## Loyalty (2)
| Tool | Purpose |
|------|---------|
| `loyalty_check` | Points + tier |
| `loyalty_redeem` | Points as payment |

## Access Control (2)
| Tool | Purpose |
|------|---------|
| `role_set_limits` | Configure permissions |
| `authorize_check` | Can role do action? |

## Standard Sale Sequence (4 calls)
```
1. cart_create() → {cart_id: "CART-001"}
2. cart_add_item(cart_id: "CART-001", barcode: "5901234123457")
   → {item: "Tusker Lager", price: 250, tax: 40, total: 290}
3. payment_process(cart_id: "CART-001", method: "mpesa", amount: 290)
   → {status: "paid", ref: "QK7F2M9X"}
4. receipt_generate(cart_id: "CART-001") → thermal receipt
   receipt_sign(receipt_id) → {hash: "a3f2..."}
```
