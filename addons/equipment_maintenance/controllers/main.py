# -*- coding: utf-8 -*-
from odoo import http, fields
from odoo.http import request

class EquipmentMaintenanceController(http.Controller):

    @http.route('/equipment_maintenance/dashboard_data', type='json', auth='user')
    def dashboard_data(self, **kw): # Добавлен self и **kw
        # Используем request.env — это короче и стандартнее
        env = request.env
        
        equipment_count = env['equipment.item'].search_count([])
        
        # Считаем открытые заявки
        open_requests = env['maintenance.request'].search_count([
            ('state', 'in', ['draft', 'progress'])
        ])
        
        # Считаем просроченные заявки
        overdue_requests = env['maintenance.request'].search_count([
            ('state', 'not in', ['done', 'cancel']),
            ('planned_date', '<', fields.Date.today()), # Используем встроенный fields.Date
        ])
        
        return {
            'equipment_count': equipment_count,
            'open_requests': open_requests,
            'overdue_requests': overdue_requests,
        }