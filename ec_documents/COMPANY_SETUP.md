# Company setup sheet

Everything below goes to **Settings → Users & Companies → Companies →
*company* → Printed Documents tab**. Nothing here needs code.

Upload each company's logo on the General Information tab, or let the
**Set up letterheads** action write the demo logos shipped in
`static/img/`.

Three of the four logo images already carry the company name, so their
"Text next to the logo" stays empty. Only ZENITH needs it, because its image
is the word ZENITH alone and the two lines under it are text.

A company whose fields are all left empty prints the original Northwind
letterhead, so Northwind itself needs no change.

In the footer columns, a line wrapped in `** **` prints **bold**, and a line
wrapped in `## ##` prints bold in the company's own accent colour — that is
how the company name and the web address are printed on these letterheads.

Every value below — where the header splits, how wide each footer column is,
how far the footer text is indented, the exact colours — was measured off the
company's own printed template, not guessed by eye.

---

## Northwind Industrial GmbH — unchanged

Leave the new fields empty. The letterhead and the footer print exactly as
before. Tax prints as **VAT (19%)**.

---

## Helios Associates

Logo on the right at just under half width, a grey rule opposite it, two footer
columns, and the grey-and-blue bar at the very bottom of the page.

| Field | Value |
|---|---|
| Logo position | `right` |
| Logo height (mm) | `13` |
| Header split (%) | `45` |
| Accent colour (hex) | `#255794` |
| Rule colour (hex) | `#7F7F7F` |
| Rule opposite the logo | ✔ |
| Rule distance from the top (mm) | `9` |
| Print the address block in the header | ✘ |
| Footer column widths | `45,44` |
| Footer left indent (mm) | `10` |
| Footer type size (pt) | `9` |
| Footer rule runs to the paper edge | ✘ |
| Strip at the very bottom | `static/img/helios_strip.png` |
| Tax name | `GST` |
| Tax rate | `18` |
| Sales Contact (printed) | `Sales Manager` |
| Sales Tel (printed) | `92-300-0000000` |
| Sales Email (printed) | `sales@helios-demo.pk` |

**Footer column 1**

```
**HELIOS ASSOCIATES**
48-B Main Boulevard, Lahore 54000
Cell: +92-300-000-0000
Tel.: +92-42-3700 0000
```

**Footer column 2**

```
NTN: 0000000-0
info@helios-demo.pk
##www.helios-demo.pk##
```

Columns 3 and 4: empty.

---

## ZENITH FZ LLC

Logo on the right with two lines of text under it, no rules anywhere, three
footer columns in grey.

| Field | Value |
|---|---|
| Logo position | `right` |
| Logo height (mm) | `13` |
| Header split (%) | *(empty = 58.4)* |
| Accent colour (hex) | `#1F3864` |
| Rule opposite the logo | ✘ |
| No rule above the footer | ✔ |
| Footer column widths | `46,24,19` |
| Footer left indent (mm) | `8` |
| Footer type size (pt) | `9` |
| Tax name | `VAT` |
| Tax rate | `5` |
| Sales Contact (printed) | `Sales manager` |
| Sales Tel (printed) | `971-50-0000000` |
| Sales Email (printed) | `sales@zenith-demo.ae` |

**Text next to the logo** (printed under it, right aligned)

```
ZENITH FZ-LLC
Industrial Solutions
```

**Footer column 1**

```
**ZENITH FZ LLC**
Compass Building, Office 4821
Al Hamra Industrial Zone-FZ
Ras Al Khaimah, United Arab Emirates
```

**Footer column 2**

```
Cell.:  +971-50-000 0000
email: info@zenith-demo.ae
web:   www.zenith-demo.ae
```

**Footer column 3**

```
Reg.:  0000000
TRN:  100000000000000
```

---

## Granite Materials Co.

Logo on the left, three footer columns, green rule running to the paper
edge.

| Field | Value |
|---|---|
| Logo position | *(empty = left)* |
| Logo height (mm) | `18` |
| Accent colour (hex) | `#008F00` |
| Rule colour (hex) | `#008F00` |
| Print the address block in the header | ✘ |
| Footer column widths | `45,24,20` |
| Footer left indent (mm) | `10` |
| Footer type size (pt) | `9` |
| Footer rule runs to the paper edge | ✔ |
| Tax name | `GST` |
| Tax rate | `18` |
| Sales Contact (printed) | `Sales manager` |
| Sales Tel (printed) | `92-300-0000000` |
| Sales Email (printed) | `sales@granite-demo.pk` |

Text next to the logo: empty. `Granite logo.png` already contains "Cement
Pakistan Company", so typing it again would print it twice.

**Footer column 1**

```
##GRANITE MATERIALS COMPANY##
124 Main Boulevard, Lahore 54000
Cell: +92-300-000-0000
Tel.: +92-42-3700 0000
```

**Footer column 2**

```
NTN: 0000000-0
info@granite-demo.pk
##www.granite-demo.pk##
```

**Footer column 3**

```
Demo Bank Limited
IBAN:  PK00 DEMO 0000 0000 0000
Swift:  DEMOPKKAA
```

---

## VERTEX

Logo on the left, three footer columns, light green rule running to the
paper edge.

| Field | Value |
|---|---|
| Logo position | *(empty = left)* |
| Logo height (mm) | `18` |
| Accent colour (hex) | `#008F00` |
| Rule colour (hex) | `#59B659` |
| Print the address block in the header | ✘ |
| Footer column widths | `45,24,20` |
| Footer left indent (mm) | `10` |
| Footer type size (pt) | `9` |
| Footer rule runs to the paper edge | ✔ |
| Tax name | `GST` |
| Tax rate | `18` |
| Sales Contact (printed) | `Sales Manager` |
| Sales Tel (printed) | `92-300-0000000` |
| Sales Email (printed) | `projects@vertex-demo.pk` |

Text next to the logo: empty — "Vertex Engineering" is part of the logo
image.

**Footer column 1**

```
##VERTEX##
124 Main Boulevard, Lahore 54000
Cell: +92-300-000-0000
Tel.: +92-42-3700 0000
```

**Footer column 2**

```
NTN: 0000000-0
info@vertex-demo.pk
##www.vertex-demo.pk##
```

**Footer column 3**

```
Demo Bank Limited
IBAN:  PK00 DEMO 0000 0000 0000
Swift:  DEMOPKKAX
```

---

## The rest of the Printed Documents tab

Already there and per company as well; fill them for each new company so the
documents do not fall back to the Northwind wording:

* Fax
* Purchase order: billing address, documents required, shipping
  instructions, warranty
* Proforma invoice: default bank details
* Footer bank details (Bank / IBAN / Swift / A/C Nr.) — only used by the
  original Northwind footer, so the new companies leave them empty and put
  their bank in a footer column instead

## Tax

The tax name and rate come from the company, so the totals read **GST (18%)**
for Helios Associates, Granite Materials and VERTEX, **VAT (5%)** for ZENITH and
**VAT (19%)** for Northwind. The row is printed on every document whether
or not tax is charged; when a line actually carries a tax, that tax's own
rate is printed instead of the one typed here.

## Contact block

Contact, Tel and Email in the top right come from the company defaults
above, and stay editable on each document in its Printed Document tab
(Contact (printed) / Contact Tel (printed) / Contact Email (printed)).

## Printing

The print entries are named without a company:

* Quotation / Order (Letterhead)
* Order Confirmation (Letterhead)
* Proforma Invoice (Letterhead)
* RFQ / Purchase Order (Letterhead)
* Invoice (Letterhead)
* Delivery Note (Letterhead)

Each prints with the letterhead of the company the document belongs to.

## If something sits a little off

* Logo too large or small → "Logo height (mm)" only; the width follows, so
  the logo never stretches.
* Logo starts too far left or right → "Header split (%)".
* Footer columns not under the same place as the template → "Footer column
  widths", a comma-separated list; the page number always keeps the last 11%.
* Footer text too close to the left edge → "Footer left indent (mm)".
* Footer type too small or too large → "Footer type size (pt)"; a company
  that leaves it empty prints at 8pt.
* The rule opposite the logo sitting too high or too low → "Rule distance
  from the top (mm)"; empty puts it halfway down the logo.

The four logo files inside the module are trimmed to the artwork. A logo
with transparent space around it prints that space too, which is what made
the VERTEX logo sit right of the text under it and left the ZENITH lines short
of the logo's edge.
