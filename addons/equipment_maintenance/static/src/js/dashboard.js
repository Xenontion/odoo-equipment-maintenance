/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component, useState, onWillStart } from "@odoo/owl";
import { rpc } from "@web/core/network/rpc"; // Импортируем напрямую (Odoo 18 style)

export class EquipmentDashboard extends Component {
    setup() {
        this.state = useState({
            data: {
                equipment_count: 0,
                open_requests: 0,
                overdue_requests: 0,
            },
        });

        onWillStart(async () => {
            try {
                // В Odoo 18 используем импортированную функцию rpc
                const result = await rpc("/equipment_maintenance/dashboard_data", {});
                if (result) {
                    this.state.data = result;
                }
            } catch (error) {
                console.error("Dashboard RPC failed:", error);
            }
        });
    }
}

EquipmentDashboard.template = "EquipmentMaintenance.Dashboard";

registry.category("actions").add("equipment_maintenance.dashboard", EquipmentDashboard);