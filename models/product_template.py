from odoo import models, fields, api


class ProductTemplate(models.Model):
    _inherit = "product.template"

    price_with_tax = fields.Monetary(
        string="Sales Price incl. Tax",
        compute="_compute_price_with_tax",
        currency_field="currency_id",
    )

    @api.depends("taxes_id", "list_price")
    @api.depends_context("company")
    def _compute_price_with_tax(self):
        for record in self:
            taxes = record.taxes_id._filter_taxes_by_company(self.env.company)
            if taxes:
                res = taxes.compute_all(
                    record.list_price,
                    currency=record.currency_id,
                    product=record,
                )
                record.price_with_tax = res["total_included"]
            else:
                record.price_with_tax = record.list_price


class ProductProduct(models.Model):
    _inherit = "product.product"

    price_with_tax = fields.Monetary(
        string="Sales Price incl. Tax",
        compute="_compute_price_with_tax",
        currency_field="currency_id",
    )

    @api.depends("lst_price", "product_tmpl_id", "taxes_id")
    @api.depends_context("company")
    def _compute_price_with_tax(self):
        for record in self:
            taxes = record.taxes_id._filter_taxes_by_company(self.env.company)
            if taxes:
                res = taxes.compute_all(
                    record.lst_price,
                    currency=record.currency_id,
                    product=record,
                )
                record.price_with_tax = res["total_included"]
            else:
                record.price_with_tax = record.lst_price
