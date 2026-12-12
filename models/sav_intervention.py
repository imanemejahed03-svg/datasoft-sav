
from odoo import models, fields, api


class SavIntervention(models.Model):
    _name = 'sav.intervention'
    _description = 'Intervention technique'
    _order = 'create_date desc'

    name = fields.Char(
    string='Référence',
    required=True,
    copy=False,
    readonly=True,
    default='Nouvelle intervention'
)
    
    request_id = fields.Many2one(
        'sav.request',
        string='Demande SAV',
        required=True,
        ondelete='cascade'
    )

    technician_id = fields.Many2one(
        'res.users',
        string='Technicien'
    )

    planned_date = fields.Date(
        string='Date prévue',
        required=True
    )

    intervention_date = fields.Date(
        string='Date de réalisation'
    )

    diagnosis = fields.Text(
        string='Diagnostic'
    )

    solution = fields.Text(
        string='Solution appliquée'
    )

    cost = fields.Float(
        string='Coût de l’intervention'
    )

    state = fields.Selection(
        [
            ('planned', 'Planifiée'),
            ('in_progress', 'En cours'),
            ('done', 'Terminée'),
            ('cancelled', 'Annulée'),
        ],
        string='État',
        default='planned',
        required=True
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('name'):
                vals['name'] = (
                    self.env['ir.sequence'].next_by_code(
                        'sav.intervention'
                    ) or 'Nouvelle intervention'
                )
        return super().create(vals_list)
