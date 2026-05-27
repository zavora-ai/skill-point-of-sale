# Point of Sale Skill

> Complete POS operations for AI agents — ring up sales, process payments (cash/card/M-Pesa/QR), manage carts, loyalty, e-invoices, receipts, shifts, and refunds. 38 tools, 22 e-invoice standards, 24 languages.

[![Skill Standard](https://img.shields.io/badge/standard-agentskills.io-blue)](https://agentskills.io)
[![MCP Server](https://img.shields.io/badge/mcp--server-mcp--pos-green)](https://github.com/zavora-ai/mcp-pos)
[![ADK-Rust Enterprise](https://img.shields.io/badge/ADK--Rust-Enterprise-purple.svg)](https://enterprise.adk-rust.com)
[![License](https://img.shields.io/badge/license-Apache--2.0-orange)](LICENSE)

## What This Skill Does

| Workflow | Calls | What It Achieves |
|----------|-------|------------------|
| Standard Sale | 4 | Scan → pay → receipt |
| Mobile Money | 4 | QR → M-Pesa → receipt |
| Split Payment | 5 | Cash + card combined |
| Shift Close | 1 | Cash reconciliation + variance |
| Refund | 2 | Authorization → return |

### Without This Skill vs With

| Without | With |
|---------|------|
| Manual register operations | AI-assisted checkout |
| Paper-only receipts | Digital + thermal + bilingual |
| No loyalty integration | Auto points + tier pricing |
| Manual cash counting | Automated reconciliation |
| Single payment method | Split tender, QR, multi-currency |

## Installation

```bash
git clone https://github.com/zavora-ai/skill-point-of-sale.git \
  ~/.skills/skills/point-of-sale
```

## Requirements

**Required:** `mcp-pos` (38 tools)

**Cross-MCP:**
- `mcp-inventory` — auto stock deduction on sale, restock on return
- `mcp-pricing` — dynamic tier pricing, promotions
- `mcp-messaging` — digital receipts via SMS/push
- `mcp-analytics` — real-time sales dashboards
- `mcp-workflow` — approval workflows for voids/refunds

## Folder Structure

```
point-of-sale/
├── SKILL.md                       # Decision tree + 5 workflows + fiscal compliance
├── scripts/
│   └── cash_reconciliation.py     # Expected vs counted variance
├── assets/
│   └── receipt-template.md        # Thermal receipt format
├── references/
│   ├── tool-sequences.md          # 38 tools in 7 categories
│   ├── cross-mcp-workflows.md     # POS + Inventory + Pricing + Messaging
│   └── examples.md                # M-Pesa sale, split payment, shift close
├── README.md
└── LICENSE
```

## Example

**User:** "Ring up a Tusker and bread, customer paying M-Pesa"

**Result:**
```
Cart created → 2 items scanned → Total: KES 365.40
QR generated → M-Pesa payment confirmed (ref: QK7F2M9X)
Receipt printed + signed ✅
Loyalty: +36 points earned
```

## Success Criteria

| Metric | Target |
|--------|--------|
| Transaction accuracy | Payment ≥ cart total always |
| Fiscal compliance | Every receipt signed (hash chain) |
| Role enforcement | Voids/refunds require authorization |
| Shift balance | Variance flagged if > KES 100 |

## MCP Compatibility

| Server | Integration |
|--------|-------------|
| `mcp-inventory` | Stock deduction on sale |
| `mcp-pricing` | Dynamic pricing rules |
| `mcp-messaging` | Digital receipts |
| `mcp-analytics` | Sales dashboards |
| `mcp-workflow` | Approval gates |

## Contributors

| [<img src="https://github.com/jkmaina.png" width="80px;" alt=""/><br /><sub><b>James Karanja Maina</b></sub>](https://github.com/jkmaina) |
|:---:|

## License

Apache-2.0

---

Part of the [ADK-Rust Enterprise](https://enterprise.adk-rust.com) skills ecosystem. Built with ❤️ by [Zavora AI](https://zavora.ai)
