# Odoo 17 — Multi-Company Letterhead Reports

**Six print-ready business documents drawn from one QWeb layout. Each company prints its own
letterhead, footer and tax wording from fields on `res.company` — no extra templates, no Python.**

![Odoo 17](https://img.shields.io/badge/Odoo-17.0-714B67)
![Type](https://img.shields.io/badge/build-XML%20only-informational)
![Install](https://img.shields.io/badge/install-Apps%20→%20Import%20Module-success)
![License](https://img.shields.io/badge/license-LGPL--3-blue)

![Demo](docs/demo.gif)

> The companies, logos, addresses and bank details throughout this repository are invented for
> the demo. The module was built for a production Odoo 17 Enterprise database.

---

## What it does

Odoo gives every company the same report template. A trading group running five companies on one
database ends up with five near-identical copies of each template, and a layout change has to be
made five times.

This module takes the other route: **one layout, driven by data.** Header geometry, logo side,
rule colours, footer columns, tax label and the printed contact are all fields on the company.
Adding a sixth company means filling a form, not writing a template.

| Document | Model | Printed from |
|---|---|---|
| Quotation | `sale.order` | Sales |
| Order Confirmation | `sale.order` | Sales |
| Proforma Invoice | `sale.order` | Sales |
| RFQ / Purchase Order | `purchase.order` | Purchase |
| Invoice / Credit Note | `account.move` | Accounting |
| Delivery Note | `stock.picking` | Inventory |

---

## Gallery

<table>
<tr>
<td width="33%"><img src="docs/img/01-quotation.png" alt="Quotation"><br/><sub><b>Quotation</b> — logo left, company block under a navy rule, German-style four-column footer</sub></td>
<td width="33%"><img src="docs/img/02-proforma.png" alt="Proforma invoice"><br/><sub><b>Proforma Invoice</b> — logo right with a rule opposite it, two-column footer, bottom strip</sub></td>
<td width="33%"><img src="docs/img/03-invoice.png" alt="Invoice"><br/><sub><b>Invoice</b> — printed from Accounting, logo right with text under it, VAT (5%)</sub></td>
</tr>
<tr>
<td><img src="docs/img/04-purchase-order.png" alt="Purchase order"><br/><sub><b>Purchase Order</b> — billing/delivery address box, free-text sections, full-bleed footer rule</sub></td>
<td><img src="docs/img/05-delivery-note.png" alt="Delivery note"><br/><sub><b>Delivery Note</b> — no price columns, packing table with an automatic TOTAL row</sub></td>
<td><img src="docs/img/06-order-confirmation.png" alt="Order confirmation"><br/><sub><b>Order Confirmation</b> — the same layout, a different document</sub></td>
</tr>
</table>

---

## How it works

The interesting part is not the styling — it is what had to be solved to make one template behave
on `wkhtmltopdf`.

**The layout paginates itself.** `wkhtmltopdf` draws a running header and a repeating `thead` *on
top of* the content from page two onward. So the layout does neither. It estimates every row's
height from its description text in paper millimetres, decides where each sheet ends, and prints
the letterhead and the column headings at the top of every sheet in the normal body flow, with a
hard page break in between. A single long item description is split into printed pieces so it can
continue on the next sheet rather than jumping to it whole.

**Everything below the item table flows on as blocks.** Totals, terms, free-text sections, bank
details, the packing table and the sign-off are each cut into small blocks and packed from where
the item rows stop. Before that, the whole tail was one unit — if it did not fit it jumped to the
next page and left a wide empty band above the footer.

**Tables, not floats or absolute positioning.** `wkhtmltopdf`'s engine does not reliably contain
floats, and an absolutely positioned box reserves no space at all. Both let the letterhead print
*over* the document title even though the browser preview looked right. A table row always grows
to fit its cells, so an overlap is impossible.

**The stylesheet is repeated in all three wrappers.** Odoo extracts the `.header`, `.article` and
`.footer` divs and renders each as its own HTML document; anything outside them is discarded. The
wrappers also carry no second class, because Odoo matches them by exact class name.

**Borders are reset first, then re-applied.** On a database with DIN 5008 or a debranding module
installed, every table in every report is already styled by someone else. The layout strips borders
and colours from everything with `!important`, then puts its own back with higher specificity, so
the document prints the same regardless of what else is installed.

**Footer details that only show up in print.** A 0.6 pt hairline disappears in the footer band
(it is laid out in its own viewport and scaled, so the line falls under a pixel) — a 1 px
background band always prints. A `margin-top` inside a table cell collapses away, so the rule
opposite the logo is positioned with padding on a wrapper. A full-bleed strip has to be sized in
pixels with symmetrical negative margins; `position: fixed` gets pushed out of the band entirely.

---

## Install

1. **Uninstall any previous build first** — Apps → clear the *Apps* filter → search the module →
   ⋮ → Uninstall.
2. Apps → **Import Module** → select the zip → tick **Force init** → *Import App*.

No shell access, no server restart, no Python. Custom fields are created as manual fields
(`ir.model.fields` with `state=manual`, `x_` prefix).

**Server requirement:** `wkhtmltopdf` 0.12.6 *with patched qt* — the build Odoo ships with. The
unpatched build does not render the headers and footers correctly.

## Configure

Settings → Users & Companies → Companies → *company* → **Printed Documents** tab.

Or run it in one click: select the companies in the list → Actions (⚙) → **Set up letterheads**.
The server action in [`data/company_setup.xml`](ec_documents/data/company_setup.xml) writes every
letterhead value, the logo and the bottom strip for each demo company, and can be re-run at any
time.

[`COMPANY_SETUP.md`](ec_documents/COMPANY_SETUP.md) lists every field with the value each demo
company uses, and what to change when something sits a little off.

### The fields that drive the letterhead

| Field | What it moves |
|---|---|
| `x_ec_logo_side`, `x_ec_logo_mm` | logo left or right, and its height (width follows) |
| `x_ec_head_split` | where the page splits between logo and the right-hand block |
| `x_ec_head_text`, `x_ec_head_block` | text beside or under the logo; the address block |
| `x_ec_head_rule`, `x_ec_head_rule_mm` | the rule opposite the logo, and how far down it sits |
| `x_ec_accent`, `x_ec_rule_color` | the company's colours |
| `x_ec_foot_1` … `x_ec_foot_4` | footer columns — `**bold**`, `##bold in the accent colour##` |
| `x_ec_foot_widths`, `x_ec_foot_indent`, `x_ec_foot_pt` | footer geometry |
| `x_ec_foot_rule_full`, `x_ec_foot_no_rule`, `x_ec_foot_img` | the rule above the footer, the strip below it |
| `x_ec_tax_label`, `x_ec_tax_rate` | GST (18%), VAT (5%), VAT (19%) … |
| `x_ec_sales_contact`, `x_ec_sales_phone`, `x_ec_sales_email` | the printed contact block |

Every field printed on a document is also editable on the document itself, on its own
*Printed Document* tab — so a one-off wording change needs no configuration and no developer.

---

## Layout

```
ec_documents/
├── report/
│   ├── ec_layout.xml           shared layout: styles, letterhead, pagination, footer
│   ├── report_sale.xml         quotation · order confirmation · proforma invoice
│   ├── report_purchase.xml     RFQ · purchase order
│   ├── report_invoice.xml      invoice · credit note
│   ├── report_delivery.xml     delivery note · packing details
│   └── paperformat.xml         A4, margins from the corporate template
├── data/
│   ├── ir_model_fields.xml     every manual field
│   ├── company_setup.xml       logos + the one-click "Set up letterheads" action
│   └── server_actions.xml      "Fetch from Invoice" on a delivery order
├── views/                      the "Printed Document(s)" tabs
├── security/                   access rule for the packing-line model
└── COMPANY_SETUP.md            per-company value sheet
```

---

## Notes

* The tax **label** comes from the company; the tax **amount** comes from Odoo's own tax engine.
  A company with no `account.tax` record prints `GST (18%)` with `0.00` next to it until a real
  18% sales tax is created for that company and put on the lines.
* Taxes, and most accounting configuration, are per company in Odoo — each new company needs its
  own chart of accounts before any tax can be created.
* The packing lines on a delivery note are a manual model (`x_ec_packing_line`) typed on the
  transfer; the report adds the TOTAL row.

## License

LGPL-3. See [LICENSE](LICENSE).
