from odoo import models, fields, api, _
from odoo.orm.commands import Command


class PurchaseOrder(models.Model):
	_inherit = 'purchase.order'
	
	is_vendor_products = fields.Boolean(string='Show Vendor Products')
	
	@api.onchange('partner_id')
	def _onchange_partner_id(self):
		"""Clears order line if vendor is changed"""
		if self.is_vendor_products:
			self.order_line = [Command.clear()]
	
