from __future__ import annotations
import frappe


def execute(filters=None):
    filters = filters or {}
    # simple report: total OT completed per technician
    data = frappe.get_all('Orden Taller', filters={'estado':'Completada'}, fields=['name','total'])
    # placeholder aggregation
    return ['OT', 'Total'], [[d.name, d.total] for d in data]
