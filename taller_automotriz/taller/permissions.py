from __future__ import annotations
import frappe


def vehiculo_permission_query(user):
    # Portal users should only see their Vehicles
    user = user or frappe.session.user
    if 'CLIENTE_WEB' in frappe.get_roles(user):
        return "`tabVehículo`.owner = '{user}'".format(user=user)
    return None


def has_permission_vehiculo(doc, ptype, user):
    user = user or frappe.session.user
    if 'CLIENTE_WEB' in frappe.get_roles(user):
        return doc.owner == user
    return True


def orden_taller_permission_query(user):
    user = user or frappe.session.user
    if 'CLIENTE_WEB' in frappe.get_roles(user):
        return "`tabOrden Taller`.cliente = '{user}'".format(user=user)
    return None


def has_permission_orden(doc, ptype, user):
    user = user or frappe.session.user
    if 'CLIENTE_WEB' in frappe.get_roles(user):
        return getattr(doc, 'cliente', None) == user
    # hide financial fields from MECÁNICO_TALLER
    if 'MECÁNICO_TALLER' in frappe.get_roles(user):
        return True
    return True
