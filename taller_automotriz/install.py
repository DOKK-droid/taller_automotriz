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


def before_uninstall():
    frappe.db.delete("Custom Field", {"module": "Taller Automotriz"})
    frappe.db.delete("Property Setter", {"module": "Taller Automotriz"})

