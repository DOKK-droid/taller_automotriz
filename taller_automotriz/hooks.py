from __future__ import annotations

app_name = "taller_automotriz"
app_title = "Taller Automotriz"
app_publisher = "Taller"
app_description = "Modulo para gestion de taller automotriz"
app_icon = "octicon octicon-tools"
app_color = "grey"
app_version = "0.0.1"

after_install = "taller_automotriz.install.after_install"

fixtures = [
    "Role",
    "Custom Field",
    "Property Setter",
    "Workspace",
    {"dt": "DocType", "filters": [["module", "=", "Taller Automotriz"]]},
]

app_include_css = "/assets/taller_automotriz/css/taller.css"
app_include_js = "/assets/taller_automotriz/js/taller.js"
web_include_js = "/assets/taller_automotriz/js/portal_garage.js"
website_route_rules = [
    {"from_route": "/portal/gestion-vehiculos", "to_route": "gestion_vehiculos"},
]

doc_events = {
    "Vehiculo": {
        "validate": "taller_automotriz.custom.doctype.vehiculo.vehiculo.Vehiculo.validate",
        "before_save": "taller_automotriz.custom.doctype.vehiculo.vehiculo.Vehiculo.before_save",
    },
    "Orden Taller": {
        "on_submit": "taller_automotriz.custom.doctype.orden_taller.orden_taller.on_submit",
        "validate": "taller_automotriz.custom.doctype.orden_taller.orden_taller.OrdenTaller.validate",
    },
}

permission_query_conditions = {
    "Vehiculo": "taller_automotriz.taller.permissions.vehiculo_permission_query",
    "Orden Taller": "taller_automotriz.taller.permissions.orden_taller_permission_query",
}

has_permission = {
    "Vehiculo": "taller_automotriz.taller.permissions.has_permission_vehiculo",
    "Orden Taller": "taller_automotriz.taller.permissions.has_permission_orden",
}

scheduler_events = {
    "daily": [
        "taller_automotriz.taller.scheduled.check_planified_maintenances",
    ],
}
