from datetime import datetime

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class MaintenanceRequest(models.Model):

    _name = "maintenance.request"
    _description = "Maintenance Request"

    name = fields.Char(
        string="Request Reference",
        required=True,
        copy=False,
        default=lambda self: _('New')
    )

    equipment_id = fields.Many2one(
        "equipment.item",
        string="Equipment",
        required=True
    )

    user_id = fields.Many2one(
        "res.users",
        string="Requested by",
        default=lambda self: self.env.user
    )

    description = fields.Text()

    priority = fields.Selection([
        ("0", "Low"),
        ("1", "Medium"),
        ("2", "High")
    ], default="1")

    planned_date = fields.Date()

    start_date = fields.Datetime(
        string="Start Date",
        default=fields.Datetime.now,
        readonly=True
    )

    end_date = fields.Datetime(
        string="End Date",
        readonly=True
    )

    duration = fields.Float(
        string="Duration (hours)",
        compute="_compute_duration",
        store=True
    )

    state = fields.Selection([
        ("draft", "Draft"),
        ("progress", "In Progress"),
        ("done", "Done"),
        ("cancel", "Cancelled")
    ], default="draft")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name", _('New')) == _('New'):
                seq = self.env['ir.sequence'].next_by_code('maintenance.request')
                vals['name'] = seq or _('New')
        return super().create(vals_list)

    @api.depends('start_date', 'end_date')
    def _compute_duration(self):
        for rec in self:
            if rec.start_date and rec.end_date:
                rec.duration = (rec.end_date - rec.start_date).total_seconds() / 3600.0
            else:
                rec.duration = 0.0

    def action_start(self):
        for rec in self:
            if rec.state != 'draft':
                continue
            rec.state = 'progress'
            rec.start_date = fields.Datetime.now()

    def action_done(self):
        for rec in self:
            if rec.state == 'done':
                continue
            rec.state = 'done'
            rec.end_date = fields.Datetime.now()
            rec._create_history()

    def action_cancel(self):
        for rec in self:
            rec.state = 'cancel'

    def _create_history(self):
        for rec in self:
            if rec.state != 'done':
                continue
            self.env['maintenance.history'].create({
                'equipment_id': rec.equipment_id.id,
                'description': rec.description,
                'user_id': rec.user_id.id,
                'start_date': rec.start_date,
                'end_date': rec.end_date,
                'duration': rec.duration,
            })

    def unlink(self):
        for rec in self:
            if rec.state in ('progress', 'done'):
                raise UserError(
                    _('You cannot delete a request that is in progress or done.')
                )
        return super().unlink()
