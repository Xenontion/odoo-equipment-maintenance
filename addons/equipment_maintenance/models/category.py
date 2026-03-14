from odoo import models, fields, api


class EquipmentCategory(models.Model):
    _name = "equipment.category"
    _description = "Equipment Category"

    name = fields.Char(required=True)

    description = fields.Text()

    parent_id = fields.Many2one(
        "equipment.category",
        string="Parent Category"
    )

    equipment_ids = fields.One2many(
        "equipment.item",
        "category_id",
        string="Equipment"
    )

    equipment_count = fields.Integer(
        compute="_compute_equipment_count",
        string="Equipment Count"
    )

    @api.depends("equipment_ids")
    def _compute_equipment_count(self):
        for rec in self:
            rec.equipment_count = len(rec.equipment_ids)
