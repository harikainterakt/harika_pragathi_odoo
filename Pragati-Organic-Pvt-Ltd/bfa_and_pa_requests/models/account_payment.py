from odoo import models, fields, api, _

class AccountPayment(models.Model):
    _inherit = 'account.payment'

    advice_id = fields.Many2one('payment.advice', string='Advice Id')

    


