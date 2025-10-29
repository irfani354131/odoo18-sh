from odoo import models, fields, api
from datetime import date

class HREmployee(models.Model):
    _inherit = 'hr.employee'

    productivity_today = fields.Float(
        string='Productivity Today (Kg)',
        compute='_compute_productivity',
        store=True,
    )
    productivity_this_month = fields.Float(
        string='Productivity This Month (Kg)',
        compute='_compute_productivity',
        store=True,
    )

    def _convert_to_kg(self, rec):
        if rec.uom == 'gr':          
            return rec.total_productivity / 1000
        elif rec.uom == 'kg':        
            return rec.total_productivity
        elif rec.uom == 'ton':       
            return rec.total_productivity * 1000
        return rec.total_productivity

    def _compute_productivity(self):
        Productivity = self.env['x.productivity']
        today = date.today()
        month_start = today.replace(day=1)

        for emp in self:
            records = Productivity.search([('employee_id', '=', emp.id)])

            emp.productivity_today = sum(
                self._convert_to_kg(r)
                for r in records.filtered(lambda r: r.date == today)
            )

            emp.productivity_this_month = sum(
                self._convert_to_kg(r)
                for r in records.filtered(lambda r: r.date >= month_start)
            )
