# Letterhead Documents — technical notes

Odoo 17 Enterprise. Installs through **Apps → Import Module**, no shell
access needed.

## Install

1. **Uninstall the previous build first.** Apps → clear the "Apps" filter →
   search `ec_documents` → ⋮ → Uninstall. The Python build used fields
   without the `x_` prefix; leaving both installed causes conflicts.
2. Apps → **Import Module** → select the zip → tick **Force init** →
   Import App.

## Configure after install

**Logo** — Settings → Users & Companies → Companies → Northwind Industrial GmbH.

**Company fields** (same screen, under Phone):

| Field | Value |
|---|---|
| Fax | `+49 (0)40 1234 5671` |
| Sales Contact (printed) | `Sales Manager` |
| Sales Email (printed) | `sales@northwind-demo.de` |

**Customer Nr.** reads the partner's Reference field. Contacts → open the
customer → set Reference (e.g. `100001`).

## Printing

Open a quotation → ⚙ → Print → **Quotation / Order (Letterhead)**. The six
print entries are:

* Quotation / Order (Letterhead) — sale.order
* Order Confirmation (Letterhead) — sale.order
* Proforma Invoice (Letterhead) — sale.order
* RFQ / Purchase Order (Letterhead) — purchase.order
* Invoice (Letterhead) — account.move
* Delivery Note (Letterhead) — stock.picking

Each one prints with the letterhead of the company the document belongs to,
so the same six entries serve all five companies.

## Layout specs

Taken from the `.docx`, not estimated by eye.

| Setting | Value |
|---|---|
| Page | A4, margins top 36 mm, left 23, right 20, bottom 24 |
| Font | Arial — 9 pt body, 16 pt title, 8 pt footer (9 pt on the four new companies) |
| Navy | `#002060` |
| Grey | `#595959` / `#999999` |
| Item columns | 8.6% / 49.8% / 15.1% / 13.2% / 13.2% |

## Three things worth knowing

**Wrapper class names matter.** The `.header`, `.article` and `.footer` divs
carry no second class. Odoo matches them by exact class name when splitting
the HTML for wkhtmltopdf; adding another class stops the letterhead becoming
a running header and it prints over the document title instead.

**The stylesheet is repeated in all three wrappers.** Each is rendered as its
own HTML document, so a stylesheet outside them is discarded.

**Borders are reset first.** DIN 5008 and `aw_odoo_debrand` style every table
in a report. The layout strips borders from everything, then re-applies only
the Northwind ones with higher specificity.

## Sales Terms

Delivery Time, Packing and Price Term already exist on this database from
`aw_sale_custom` and `aw_purchase_custom`. This module does not duplicate
them — the report checks `doc._fields` for each and prints whichever it
finds, leaving the line out when absent.

If a term prints blank, its technical name is not in the list. Find the real
name with:

```sql
SELECT name, field_description, relation FROM ir_model_fields
WHERE model = 'sale.order'
  AND relation IN ('delivery.time', 'sale.packing', 'price.validity');
```

Then add it to the `t_delivery` / `t_packing` / `t_validity` lines in
`report/report_sale.xml` and `report/report_purchase.xml`.

## Multi-page documents

The layout builds the pages itself: every page gets the letterhead and the
item column headings, with a page break in between. If a long page ever
spills onto an extra blank-headed page on your server, raise `ec_safety`
in `report/ec_layout.xml` by 3–5; if pages look too empty, lower it.

## Changes in 27.4

* Northwind footer: the register column and the bank column move right and
  the two gaps between the three blocks are now equal (about 16 mm each).
  Column widths 27 / 30 / 32 %, page number keeps the last 11 %.

## Changes in 27.3

* The rule opposite the logo is positioned with padding on a wrapper instead
  of a top margin. A top margin inside a table cell collapsed away, so the
  rule printed at the very top of the page however many millimetres it was
  given. The rule is also a 1 px band now rather than a hairline border.

## Changes in 27.2

* The rule opposite the logo now meets the logo. The logo is an inline
  image, so the leading above its baseline pushed it down the page while the
  rule kept its own distance from the top; the wrapper's font size and line
  height are zeroed, which removes that gap. This also lifts the left-hand
  logos to the top of their cell.

## Changes in 27.1

* The four logo files are trimmed to the artwork. Each carried 20 to 35 px
  of transparent space, which printed as an invisible margin: it pushed the
  VERTEX logo right of the text under it and left ZENITH's two lines short of
  the logo's right edge. Both now line up, and the visible logo is a little
  larger at the same height setting.
* The second footer column moves right on Helios Associates, Granite Materials
  and VERTEX (column widths 45,44 and 45,24,20).
* **Rule distance from the top (mm)** is a new field, for the rule opposite
  the logo; empty keeps it halfway down the logo. Helios Associates is set to
  9 mm.
* Northwind footer: the keys were too narrow for the larger type and the
  values ran into them, so "Handelsregister:" and the bank keys are wider
  and the columns are re-balanced.

Re-run **Set up letterheads** after upgrading.

## Changes in 27.0

* The sign-off prints the company name on its own; it used to read "For
  Northwind Industrial GmbH".
* Footer type size is a field on the company, **Footer type size (pt)**. A
  company that leaves it empty prints at 8pt, one point larger than before,
  and the four new companies are set to 9pt so the footer reads at the same
  size as the document.
* Larger logos: Helios Associates 13 mm (its header splits at 45% now, to
  give the wide logo the room), ZENITH 13 mm, Granite Materials and VERTEX 18 mm.
* The rule opposite the logo is placed from the logo's height, so it meets
  the middle of the logo as it does on the printed letterhead.

Re-run **Set up letterheads** after upgrading: the new logo sizes and the
footer type size are written by it.

## Changes in 26.9

* The full-width footer rule now prints for VERTEX and Granite Materials. It was
  drawn as a hairline border in millimetres, which fell under a pixel once
  wkhtmltopdf scaled the footer and vanished; it is now a 1 px band with a
  background colour, bled in pixels like the strip.

## Changes in 26.8

* The bottom strip is centred. Its width is tied to its box rather than
  fixed at 794px: the fixed width and the negative margins did not match the
  footer's own viewport, which left the bar off centre with a wide gap on
  the right. Equal negative margins with a 100% wide image are symmetrical
  whatever that viewport is, and any overshoot is clipped at the paper edge.

## Changes in 26.7

* The bottom strip is bled in pixels. Inside the footer wkhtmltopdf lays out
  in its own viewport and scales the result onto the page, so neither
  millimetres nor percentages describe the paper: -16mm and -9% both came
  out as about 3 mm. At 96 dpi the sheet is 794 px and a 16 mm margin is
  60 px, and pixels scale with the layout, so the bar now reaches both
  edges.

## Changes in 26.6

* The bottom strip now reaches both edges of the paper. Its bleed is in per
  cent rather than millimetres: wkhtmltopdf renders the footer in its own
  viewport, where a -16mm margin came out as about 3 mm, so the bar stopped
  short on both sides.
* Body text is forced to black. Another module on this database paints
  report text in the Odoo brand colour, which printed as a brown tint on the
  customer address, the intro line and the sign-off.

## Changes in 26.5

* The strip at the bottom of the page now prints. The footer band is 26 mm
  instead of 22 so it has room for four lines of text and the strip, and the
  strip is laid out in the normal flow: pinned with position fixed or
  absolute, wkhtmltopdf pushed it off the bottom of the band and it never
  appeared. The page budget follows the new margin.

## Changes in 26.4

* **"Set up letterheads"** server action: Settings -> Companies -> select the
  companies -> gear / Actions menu. It fills every letterhead field for
  Helios Associates, ZENITH FZ LLC, Granite Materials and VERTEX - logo, layout,
  colours, footer columns, tax name and rate, printed contact, and the
  bottom strip for Helios - from the values measured off the templates.
  Matching is by company name, it skips companies it does not recognise, and
  it can be run again at any time. The four logos and the strip ship with
  the module under `static/img`.
* The fallback footer no longer prints the Hamburg register, Steuer-Nr. and
  Demo Bank account for a company that is not German. A company
  that has not been set up yet now shows only its own address and VAT
  number, instead of Northwind' legal details.

## Changes in 26.3

Measured against the four supplied templates and made adjustable per
company, because the letterheads differ in more than their text:

| Field | What it does |
|---|---|
| Header split (%) | where the letterhead divides; Helios Associates needs half the page for its logo, the default is 58.4 |
| Rule colour (hex) | the rules, when they differ from the accent colour (Helios draws a grey rule but prints its web address in blue) |
| Footer column widths | comma separated, e.g. `39,27,23`; the page number always keeps the last 11% |
| Footer left indent (mm) | the footer text is indented on three of the four letterheads |
| Footer rule runs to the paper edge | VERTEX and Granite Materials; drawn as its own line above the table so the text does not move with it |
| Strip at the very bottom | an image pinned to the foot of the page, for the grey and blue bar of Helios Associates |
| Tax name / Tax rate | GST (18%) for Helios, Granite Materials and VERTEX, VAT (5%) for ZENITH, VAT (19%) for Northwind |
| Sales Tel (printed) | the Tel in the contact block, per company |

* Contact, Tel and Email in the contact block now all come from the company
  defaults and all three stay editable per document (Contact Tel (printed)
  is new on quotations, purchase orders, invoices and delivery notes).
* `helios_bottom_strip.png` is supplied with the module; upload it on the
  Helios Associates company record.

## Changes in 26.2

* Contact, Tel and Email in the right-hand block use the same label width as
  Doc. Nr., Date and Your ref., so every value in that column starts on the
  same vertical line. Applies to all six documents and every company.

## Changes in 26.0 - multi-company letterheads

Every company in the database prints the same six documents with its own
letterhead. The four templates supplied differ in layout, not only in text -
the logo sits left on two of them and right on the other two, the footer has
two or three columns, and the rule colour changes - so the layout itself is
now driven by fields on the company instead of being hard-coded.

New fields on **Companies -> Printed Documents**:

| Field | What it does |
|---|---|
| Logo position | `right` puts the logo on the right-hand side; empty = left |
| Logo height (mm) | default 12 |
| Text next to the logo | printed beside the logo (under it when the logo is on the right) |
| Print the address block in the header | the Northwind block under a coloured rule |
| Rule opposite the logo | the plain rule Helios Associates prints |
| Rule colour (hex) | both rules and the footer rule |
| No rule above the footer | for letterheads without one |
| Footer column 1-4 | free text, printed side by side; a line wrapped in ** ** prints bold, in ## ## bold in the company's own colour |

A company with all of them empty prints exactly as before, so Northwind is
untouched.

Also in this release:

* The purchase order's default shipping instructions and warranty text take
  the company name and e-mail from the company record instead of naming
  Northwind.
* The print entries are renamed from "(Northwind)" to "(Letterhead)", since
  they now serve every company.
* `COMPANY_SETUP.md` holds the ready-to-paste values for Helios Associates,
  ZENITH FZ LLC, Granite Materials Co. and VERTEX.

## Changes in 25.4

* The block on the right (company details, document title, Ref / Invoice
  Nr., contact) now starts exactly on the Unit Price column of the item
  table. The letterhead and the title block split at 58.4%, the same place
  the item table splits (Nr. 8.6% + Item / Description 49.8%).
* The navy rule above the company address no longer sticks out past the
  table. The letterhead, title and footer tables are border-collapsed;
  without that wkhtmltopdf added 2 px of spacing around every cell, which
  pushed the right-hand block and the rule past the edge of the page.

## Changes in 25.3

All documents:

* Side margins 16 mm instead of 21.5 mm, the same on both sides, so the
  tables and the letterhead have more room.
* The letterhead, the title block and the footer are laid out in per cent of
  the page width, so the block on the right now ends exactly where the item
  table ends.
* Column headings are aligned to the top, so "Quantity" sits on the same
  line as the first line of "Unit Price" and "Total Price".
* The VAT row always carries its rate, as in VAT (19%), even when no VAT is
  charged. The rate comes from the lines, else from the company's default
  sales tax, else 19.

Delivery note:

* Quantity is centred (nothing beside it to line up with).
* The Net Weight column is left out of the packing table when no row carries
  a net weight; the other columns share its width.
* "Printed item descriptions" on the Printed Document tab: click a line and
  the printed description opens as a text box, where Enter starts a new line.
  The lines are printed exactly as typed.

## Changes in 25.2

All documents:

* The VAT row is always printed between Sub-Total and Grand Total, on white,
  whether or not VAT applies.
* The Quantity column is aligned to the right, like the price columns beside
  it.
* A small block at the end (sign-off, bank details) may use the safety
  margin instead of pushing a sheet of its own, which left the sheet before
  it half empty.

Invoice:

* The invoice number is editable while the invoice is a draft.
* The intro line is printed only when it is typed; an empty Intro Line
  leaves the line out.

Delivery note:

* "Fetch from Invoice" button on the Printed Document tab copies the header
  fields from the customer invoice of the same order. It fills only what is
  still empty, so typed values are never overwritten.
* The transfer number is editable.
* The printed description of each move is a column on the Operations tab,
  and it takes several lines: Enter starts a new line and the lines are
  printed as typed.

## Changes in 25.1

* Invoice: the origin declaration is typed per invoice and nothing is
  printed while the field is empty. The country of manufacture differs from
  one invoice to the next, so no wording is filled in automatically; the
  template sentence sits in the placeholder to type over.

## Changes in 25.0

* New document: **Invoice**, printed from the customer invoice
  (Accounting). Invoice Nr., File Nr., PO Nr. and date, Customer Nr., Attn,
  shipping address, sales contact, intro line, the four terms, the origin
  declaration and the bank details are all editable text fields on a
  "Printed Document" tab; each falls back to the company default or the
  standard wording when left empty.
* New document: **Delivery Note**, printed from the delivery order (Stock).
  Same header fields, no prices and no totals, plus a **Packing Details**
  table: rows are typed on the transfer (Ref. Nr., packages, packing type,
  dimensions, net and gross weight) and the TOTAL line is added up by the
  report. Shipping marks and delivery terms print under the table.
* The item table prints without the price columns when a document carries
  no prices, and reads quantity and unit of measure from whichever field the
  model uses, so sale lines, purchase lines, invoice lines and stock moves
  all work.
* New manual model `x_ec_packing_line` with its access rule; the module is
  still XML only.

## Changes in 24.6

* Totals, terms, comments, bank details, the free-text sections and the
  sign-off are no longer one block that has to fit whole. They are packed the
  same way as the item rows and flow on from where the items stop, so the
  empty band at the foot of the first sheet is gone. Terms break between
  rows, never between a heading and its first row.
* Purchase order: the order number in the title is editable, like the
  quotation number.
* "Price Term" is labelled "Validity" on the quotation and the purchase
  order form (aw_sale_custom / aw_purchase_custom own the field).
* Quotation intro line now defaults to "Thankyou for your enquiry, we are
  pleased to quote as follows:".
* The intro line is printed pre-wrap, so line breaks typed in the Intro Line
  field are printed.

## Changes in 24.5

* Page heights recalibrated against printed PDFs. The old figures reserved
  about 40 mm more per sheet than the print uses (letterhead counted as
  21 mm instead of 12, and table lines as 3.8 mm instead of 3.45), which left
  a wide empty band above the footer. Tuning knobs sit together at the top of
  the pagination block in `report/ec_layout.xml`: `ec_head`, `ec_line`,
  `ec_cell`, `ec_safety`.
* When the totals do not fit under the last rows, only two lines of text move
  with them instead of three.

## Changes in 24.4

* The free-text sections (documents required, shipping instructions,
  warranty, shipping marks) no longer jump to a sheet of their own. They fill
  what is left of the last item sheet under the totals and terms, and
  continue at the top of the next sheet under the letterhead. A heading is
  never left alone at the foot of a sheet, and a bullet list breaks between
  bullets, never inside one.

## Changes in 24.3

* Purchase documents: **Ref Nr. (printed)** field on the RFQ/PO form (under
  the vendor). Empty: the order number is printed as before. Also used in the
  PDF file name and the Shipping Marks.
* Purchase documents: **Delivery Terms (printed)** field (Other Information
  tab, next to Payment Terms) replaces *Price validity* under Terms &
  Conditions. Empty: the Incoterm and its location are printed.
* Printed Document tab: billing and delivery address boxes are full width,
  one under the other. Enter starts a new line; lines print as typed.
* One blank line between the address box and the intro line.
* Order lines are no longer moved whole to the next page. A long description
  fills the rest of the page and continues at the top of the next one (text
  only; Nr., prices and quantity stay on the first part). At least 3 lines of
  a description are kept together at the bottom of a page.

## Still to do

* Invoice (`account.move`) — template not yet supplied
* Packing List (`stock.picking`) — template not yet supplied

## Open questions for the customer

* "Attn: Procurement Officer" is fixed text; if it varies it needs a field.
* Handelsregister, Amtsgericht and Steuer-Nr. in the footer are fixed text.
* The "Your ref." date has no matching Odoo field and is not printed.
* An older report module may still add a duplicate print entry
  to the Print menu — confirm whether it should be removed.
