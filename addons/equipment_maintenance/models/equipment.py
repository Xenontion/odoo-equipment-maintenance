from odoo import models, fields, api
from odoo.exceptions import UserError


class Equipment(models.Model):
    _name = "equipment.item"
    _description = "Equipment"

    name = fields.Char(required=True)
    serial_number = fields.Char()

    category_id = fields.Many2one(
        "equipment.category",
        string="Category"
    )

    responsible_id = fields.Many2one(
        "res.users",
        string="Responsible"
    )

    start_date = fields.Date()

    state = fields.Selection([
        ("active", "In Use"),
        ("maintenance", "Maintenance"),
        ("retired", "Retired")
    ], default="active")

    request_ids = fields.One2many(
        "maintenance.request",
        "equipment_id",
        string="Maintenance Requests"
    )

    history_ids = fields.One2many(
        "maintenance.history",
        "equipment_id",
        string="Maintenance History"
    )

    active_requests = fields.Integer(
        compute="_compute_active_requests",
        string="Active Requests"
    )

    @api.depends("request_ids.state")
    def _compute_active_requests(self):
        for rec in self:
            rec.active_requests = len(
                rec.request_ids.filtered(
                    lambda r: r.state not in ("done", "cancel")
                )
            )

    def unlink(self):
        for rec in self:
            if rec.request_ids:
                raise UserError(
                    "Cannot delete equipment with existing maintenance requests."
                )
            if rec.history_ids:
                raise UserError(
                    "Cannot delete equipment with maintenance history records."
                )
        return super().unlink()
