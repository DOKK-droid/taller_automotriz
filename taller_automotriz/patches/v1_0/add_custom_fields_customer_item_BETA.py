from __future__ import annotations
import frappe


def execute():
    # Add custom fields to Customer and Item (idempotent)
    fields = [
        {
            'doctype': 'Custom Field',
            'dt': 'Customer',
            'fieldname': 'es_flota',
            'label': 'Es Flota',
            'fieldtype': 'Check'
        },
        {
            'doctype': 'Custom Field',
            'dt': 'Customer',
            'fieldname': 'cantidad_vehiculos_activos',
            'label': 'Cantidad Vehículos Activos',
            'fieldtype': 'Int'
        },
        {
            'doctype': 'Custom Field',
            'dt': 'Item',
            'fieldname': 'es_repuesto',
            'label': 'Es Repuesto',
            'fieldtype': 'Check'
        }
    ]

    for f in fields:
        exists = frappe.db.exists('Custom Field', {'dt': f['dt'], 'fieldname': f['fieldname']})
        if not exists:
            doc = frappe.get_doc(f)
            doc.insert(ignore_permissions=True)

