# -*- coding: utf-8 -*-
{
    "name": "Letterhead Documents",
    "summary": "Multi-company letterhead QWeb PDF documents for Odoo 17",
    "description": """
Letterhead Documents (XML-only build)
=====================================

Six A4 business documents drawn from one shared QWeb layout. Each company
prints its own letterhead, footer and tax wording from fields on
res.company, so adding a company needs no new template and no code.

This build contains no Python, so it installs straight from
Apps -> Import Module. Custom fields are created as manual fields
(``x_`` prefix) and all logic lives in the QWeb templates.

Documents
---------
* Quotation              sale.order, draft / sent
* Order Confirmation     sale.order, confirmed
* Request for Quotation  purchase.order, draft / sent
* Purchase Order         purchase.order, confirmed
* Invoice                account.move, customer invoice / credit note
* Delivery Note          stock.picking, with a hand-typed packing table

Design notes
------------
* One shared layout drives header, footer and typography for every document,
  and every company: the logo side, the text beside it, the rule colours and
  the footer columns are fields on res.company, so each company prints its
  own letterhead from the same templates.
* The layout does NOT inherit web.external_layout. Some databases carry the
  DIN 5008 localisation modules, which override the standard Odoo
  layout; staying standalone avoids fighting those overrides.
* The .header, .article and .footer wrappers carry no extra classes. Odoo
  matches them by exact class name when splitting the HTML for wkhtmltopdf.
* No running header and no repeating thead. wkhtmltopdf drew both on top
  of the content on page two. The layout paginates the order lines itself
  (row heights estimated from the description text, in paper millimetres)
  and prints the letterhead and the column headings at the top of every
  sheet in the normal body flow, with a hard page break between sheets.
  Tuning: ec_safety in report/ec_layout.xml.
* Totals, terms, the free-text sections and the packing table are packed
  as blocks and flow on from where the item rows stop, so no sheet is left
  half empty.
* "Total pg(s)" now prints the real number of sheets.
* The letterhead, title block and footer are laid out with tables. Absolute
  positioning reserves no space at all, and wkhtmltopdf's engine does not
  reliably contain floats, so both allowed the letterhead to print over the
  document title even though the HTML preview looked correct. A table row
  always grows to fit its cells.
* Packing and Freight are ordinary order lines.
* Packing details of the delivery note are rows typed on the transfer
  (manual model x_ec_packing_line); the TOTAL line is added by the report.
* Delivery Time, Packing and Price Term are read from whichever custom
  fields the database already provides rather than duplicated.

Server requirement
------------------
wkhtmltopdf 0.12.6 *with patched qt*.
""",
    "version": "17.0.27.4.0",
    "category": "Sales/Sales",
    "author": "Shakil",
    "license": "LGPL-3",
    "depends": [
        "sale_management",
        "purchase",
        "account",
        "stock",
    ],
    "data": [
        "data/ir_model_fields.xml",
        "security/ir.model.access.csv",
        "report/paperformat.xml",
        "report/ec_layout.xml",
        "report/report_sale.xml",
        "report/report_purchase.xml",
        "report/report_sale_extra.xml",
        "report/report_invoice.xml",
        "report/report_delivery.xml",
        "views/res_partner_views.xml",
        "views/res_company_views.xml",
        "views/sale_order_views.xml",
        "views/purchase_order_views.xml",
        "views/account_move_views.xml",
        "data/server_actions.xml",
        "data/company_setup.xml",
        "views/stock_picking_views.xml",
    ],
    "installable": True,
    "application": False,
}
