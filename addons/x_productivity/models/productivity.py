from odoo import models, fields, api

class Productivity(models.Model):
    _name = 'x.productivity'
    _description = 'Daily Employee Productivity'

    date = fields.Date(
        string='Date',
        required=True,
        default=fields.Date.today
    )
    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        required=True
    )
    total_productivity = fields.Float(
        string='Total Productivity',
        required=True,
        default=0.0,
        digits=(16, 2)
    )
    uom = fields.Selection(
        [
            ('gr', 'Gram'),
            ('kg', 'Kilogram'),
            ('ton', 'Ton'),
        ],
        string='Unit of Measure',
        required=True,
        default='kg'
    )

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        records._update_employee_productivity()
        return records

    def write(self, vals):
        res = super().write(vals)
        self._update_employee_productivity()
        return res

    def unlink(self):
        employees = self.mapped('employee_id')
        res = super().unlink()
        employees._compute_productivity()
        return res

    def _update_employee_productivity(self):
        employees = self.mapped('employee_id')
        if employees:
            employees._compute_productivity()
