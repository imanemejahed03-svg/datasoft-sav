
from odoo import models, fields, api


class SavRequest(models.Model):
    _name = 'sav.request'
    _description = 'Demande SAV'
    _order = 'create_date desc'

    name = fields.Char(
        string='Référence',
        required=True,
        copy=False,
        readonly=True,
        default='Nouveau'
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

    request_date = fields.Date(
        string='Date de demande',
        default=fields.Date.today,
        required=True
    )

    problem_description = fields.Text(
        string='Description du problème',
        required=True
    )

    priority = fields.Selection(
        [
            ('low', 'Faible'),
            ('medium', 'Moyenne'),
            ('high', 'Haute'),
            ('urgent', 'Urgente'),
        ],
        string='Priorité',
        default='medium',
        required=True
    )

    state = fields.Selection(
        [
            ('new', 'Nouveau'),
            ('in_progress', 'En cours'),
            ('resolved', 'Résolu'),
            ('cancelled', 'Annulé'),
        ],
        string='État',
        default='new',
        required=True
    )

    intervention_ids = fields.One2many(
        'sav.intervention',
        'request_id',
        string='Interventions'
    )

    intervention_count = fields.Integer(
        string='Nombre d’interventions',
        compute='_compute_intervention_count'
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('name') or vals.get('name') == 'Nouveau':
                vals['name'] = (
                    self.env['ir.sequence'].next_by_code('sav.request')
                    or 'Nouveau'
                )
        return super().create(vals_list)

    @api.depends('intervention_ids')
    def _compute_intervention_count(self):
        for record in self:
            record.intervention_count = len(record.intervention_ids)

    def action_start(self):
        for record in self:
            record.state = 'in_progress'

    def action_resolve(self):
        for record in self:
            record.state = 'resolved'

    def action_cancel(self):
        for record in self:
            record.state = 'cancelled'
