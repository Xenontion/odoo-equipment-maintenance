{
    "name": "Equipment Maintenance",
    "version": "1.0",
    "application": True,
    "license": "LGPL-3",
    "depends": ["base", "portal", "web"],
    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        "data/sequence.xml",
        "views/equipment_views.xml",
        "views/category_views.xml",
        "views/request_views.xml",
        "views/analytics_views.xml",
        "views/dashboard_views.xml",
        # "views/portal_templates.xml",  # ТИМЧАСОВО ЗАКОМЕНТУЙТЕ (файлу немає)
        "views/menu.xml",
    ],
    "installable": True,
    "assets": {
        "web.assets_backend": [
            "equipment_maintenance/static/src/js/dashboard.js",
            "equipment_maintenance/static/src/xml/dashboard_templates.xml",
        ]
    },
}