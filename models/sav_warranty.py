
from odoo import models, fields, api
from odoo.exceptions import ValidationError


class SavWarranty(models.Model):
    _name = 'sav.warranty'
    _description = 'Garantie produit'
    _order = 'end_date desc'

    name = fields.Char(
        string='Référence',
        required=True,
        copy=False,
        default='Nouvelle garantie'
    )

    partner_id = fields.Many2one(
        'res.partner',
        string='Client',
        required=True
    )

    product_id = fields.Many2one(
        'product.product',
        string='Produit',
        required=True
    )

    start_date = fields.Date(
        string='Date de début',
        required=True
    )

    end_date = fields.Date(
        string='Date de fin',
        required=True
    )

    duration = fields.Integer(
        string='Durée (mois)'
    )

    state = fields.Selection(
        [
            ('upcoming', 'À venir'),
            ('valid', 'Valide'),
            ('expired', 'Expirée'),
        ],
        string='État de garantie',
        compute='_compute_state',
        store=True
    )

    @api.depends('start_date', 'end_date')
    def _compute_state(self):
        today = fields.Date.today()

        for record in self:
            if record.start_date and record.start_date > today:
                record.state = 'upcoming'
            elif record.end_date and record.end_date >= today:
                record.state = 'valid'
            else:
                record.state = 'expired'

    @api.constrains('start_date', 'end_date')
    def _check_dates(self):
        for record in self:
            if record.start_date and record.end_date:
                if record.end_date < record.start_date:
                    raise ValidationError(
                        "La date de fin doit être après la date de début."
                    )
