from odoo import models, fields, tools


class EquipmentMaintenanceReport(models.Model):
    _name = "equipment.maintenance.report"
    _description = "Equipment Maintenance Analytics"
    _auto = False

    category_id = fields.Many2one(
        "equipment.category",
        string="Category",
        readonly=True
    )
    equipment_count = fields.Integer(
        string="Equipment Count",
        readonly=True
    )
    request_count = fields.Integer(
        string="Requests Count",
        readonly=True
    )
    done_count = fields.Integer(
        string="Done Requests",
        readonly=True
    )
    overdue_count = fields.Integer(
        string="Overdue Requests",
        readonly=True
    )
    avg_duration = fields.Float(
        string="Avg Duration (hours)",
        readonly=True
    )

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW %s AS (
                SELECT
                    min(e.id) AS id,
                    c.id AS category_id,
                    count(distinct e.id) AS equipment_count,
                    count(r.id) AS request_count,
                    sum(CASE WHEN r.state = 'done' THEN 1 ELSE 0 END) AS done_count,
                    sum(CASE WHEN r.state != 'done' AND r.planned_date < current_date THEN 1 ELSE 0 END) AS overdue_count,
                    avg(EXTRACT(EPOCH FROM (r.end_date - r.start_date))/3600.0) AS avg_duration
                FROM equipment_item e
                LEFT JOIN equipment_category c ON e.category_id = c.id
                LEFT JOIN maintenance_request r ON r.equipment_id = e.id
                GROUP BY c.id
            )
        """ % (self._table,))
