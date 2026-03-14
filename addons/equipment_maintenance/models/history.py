from odoo import models, fields
from odoo.exceptions import UserError


class MaintenanceHistory(models.Model):

    _name = "maintenance.history"
    _description = "Maintenance History"

    equipment_id = fields.Many2one(
        "equipment.item",
        string="Equipment",
        required=True
    )

    description = fields.Text()

    user_id = fields.Many2one(
        "res.users",
        string="Responsible"
    )

    start_date = fields.Datetime()

    end_date = fields.Datetime()

    duration = fields.Float()

    def write(self, vals):
        raise UserError("Maintenance history records are not editable.")

    def unlink(self):
        raise UserError("Maintenance history records cannot be deleted.")
