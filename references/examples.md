# POS Examples

## Example 1: "Customer wants to buy 2 items, pay with M-Pesa"
```
cart_create() → {cart_id: "CART-042"}
cart_add_item(cart_id: "CART-042", barcode: "5901234123457") → {item: "Tusker 500ml", price: 250}
cart_add_item(cart_id: "CART-042", barcode: "8901234567890") → {item: "Bread", price: 65}
cart_get(cart_id: "CART-042") → {subtotal: 315, tax: 50.40, total: 365.40}
payment_qr_generate(cart_id: "CART-042", provider: "mpesa") → QR displayed
payment_process(cart_id: "CART-042", method: "mobile_money", ref: "QK7F2M9X") → paid ✅
receipt_generate(cart_id: "CART-042") → printed
```
Response: "Sale complete. Total: KES 365.40. Paid via M-Pesa (ref: QK7F2M9X). Receipt printed."

## Example 2: "Customer wants to split — part cash, part card"
```
cart_get(cart_id: "CART-055") → {total: 5000}
split_tender(cart_id: "CART-055", payments: [
  {method: "cash", amount: 2000},
  {method: "card", amount: 3000}
]) → {status: "paid", change: 0}
```
Response: "Split payment: KES 2,000 cash + KES 3,000 card = KES 5,000. Balanced ✅"

## Example 3: "Close the register for the day"
```
shift_close(shift_id: "SHIFT-007", counted_cash: 45200)
→ {expected: 45500, counted: 45200, variance: -300, status: "short"}
daily_summary() → {total_sales: 450000, transactions: 89, avg_basket: 5056}
```
Response: "Shift closed. Cash short by KES 300 (expected 45,500, counted 45,200). Day total: KES 450,000 across 89 transactions."
