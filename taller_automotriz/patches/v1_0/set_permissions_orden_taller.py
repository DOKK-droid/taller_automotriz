from __future__ import annotations
import frappe


def execute():
    """Idempotently set DocType permissions for Orden Taller to enforce permlevel 1 visibility."""
    doctype = 'Orden Taller'
    try:
        dt = frappe.get_doc('DocType', doctype)
    except Exception:
        return

    # Build permissions list: System Manager full, ADMINISTRATIVO_TALLER full (permlevel 1), RECEPCIONISTA_TALLER full (permlevel 1), MECÁNICO_TALLER limited (permlevel 0)
    perms = [
        {"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1, "permlevel": 0},
        {"role": "ADMINISTRATIVO_TALLER", "read": 1, "write": 1, "create": 1, "delete": 0, "permlevel": 0},
        {"role": "ADMINISTRATIVO_TALLER", "read": 1, "write": 1, "create": 1, "delete": 0, "permlevel": 1},
        {"role": "RECEPCIONISTA_TALLER", "read": 1, "write": 1, "create": 1, "delete": 0, "permlevel": 0},
        {"role": "RECEPCIONISTA_TALLER", "read": 1, "write": 1, "create": 1, "delete": 0, "permlevel": 1},
        {"role": "MECÁNICO_TALLER", "read": 1, "write": 1, "create": 0, "delete": 0, "permlevel": 0},
    ]

    # Replace existing permissions with ours for clarity (idempotent)
    dt.permissions = []
    for p in perms:
        dt.append('permissions', p)
    dt.save()
    frappe.db.commit()
