from odoo import http
from odoo.addons.portal.controllers.portal import CustomerPortal


class EquipmentMaintenancePortal(CustomerPortal):

    def _prepare_portal_layout_values(self):
        values = super()._prepare_portal_layout_values()
        return values

    @http.route(['/my/maintenance/requests'], type='http', auth='user', website=True)
    def portal_maintenance_requests(self, **kw):
        values = self._prepare_portal_layout_values()
        user = http.request.env.user
        domain = [('user_id', '=', user.id)]
        request_ids = http.request.env['maintenance.request'].search(domain)
        values.update({
            'request_ids': request_ids,
        })
        return http.request.render('equipment_maintenance.equipment_maintenance_portal_requests', values)

    @http.route(['/my/maintenance/request/<int:request_id>'], type='http', auth='user', website=True)
    def portal_maintenance_request_detail(self, request_id, **kw):
        request_obj = http.request.env['maintenance.request'].sudo().browse(request_id)
        if not request_obj.exists() or request_obj.user_id != http.request.env.user:
            return http.request.not_found()
        return http.request.render('equipment_maintenance.equipment_maintenance_portal_request_detail', {'maintenance_request': request_obj})
