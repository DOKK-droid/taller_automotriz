from __future__ import annotations

import json
import os

import frappe


def create_role_if_missing(role_name: str):
    if not frappe.db.exists("Role", role_name):
        role = frappe.get_doc({"doctype": "Role", "role_name": role_name})
        role.insert(ignore_permissions=True)


def after_install():
    roles = [
        "MECANICO_TALLER",
        "RECEPCIONISTA_TALLER",
        "ADMINISTRATIVO_TALLER",
        "CLIENTE_WEB",
    ]
    for role in roles:
        create_role_if_missing(role)

    fixtures_path = os.path.join(os.path.dirname(__file__), "fixtures", "tipo_servicio_seed.json")
    try:
        if os.path.exists(fixtures_path):
            with open(fixtures_path, "r", encoding="utf-8") as file:
                docs = json.load(file)

            for data in docs:
                doctype = data.get("doctype")
                name = data.get("name")
                if not doctype or not name:
                    continue
                if frappe.db.exists(doctype, name):
                    continue
                doc = frappe.get_doc(data)
                doc.insert(ignore_permissions=True)

        frappe.db.commit()
    except Exception:
        frappe.log_error(
            frappe.get_traceback(),
            "taller_automotriz.install.after_install",
        )


def before_uninstall():
    frappe.db.delete("Custom Field", {"module": "Taller Automotriz"})
    frappe.db.delete("Property Setter", {"module": "Taller Automotriz"})

