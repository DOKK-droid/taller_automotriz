from __future__ import annotations
import frappe
from frappe import _


@frappe.whitelist(allow_guest=False)
def mis_ordenes():
    user = frappe.session.user
    # return masked orders according to role
    from taller_automotriz.custom.doctype.orden_taller.orden_taller import OrdenTaller
    names = frappe.get_all('Orden Taller', filters={'cliente': user}, fields=['name'])
    out = []
    for n in names:
        doc = frappe.get_doc('Orden Taller', n.name)
        out.append(doc.as_public_dict(user))
    return out


@frappe.whitelist(allow_guest=True)
def mis_vehiculos():
    user = frappe.session.user
    if user == 'Guest':
        return []
    customer = frappe.db.get_value('Customer', {'user': user}, 'name')
    if not customer:
        return []
    vehicles = frappe.get_all('Vehiculo', filters={'empresa_propietaria': customer}, fields=['name','patente','marca','modelo','anio_fabricacion','kilometraje_actual','estado_vehiculo'])
    return vehicles


@frappe.whitelist(allow_guest=False)
def crear_vehiculo_web(data):
    """Proxy to API implementation that creates a Vehiculo (requires login)."""
    from taller_automotriz.taller_automotriz.www.api import crear_vehiculo_web as api_create
    return api_create(data)


@frappe.whitelist(allow_guest=False)
def detalle_vehiculo(name):
    user = frappe.session.user
    customer = frappe.db.get_value('Customer', {'user': user}, 'name')
    v = frappe.get_doc('Vehiculo', name)
    if v.empresa_propietaria != customer and 'System Manager' not in frappe.get_roles(user):
        frappe.throw(_('No tienes permiso para ver este vehículo'))
    out = v.as_dict()
    if 'System Manager' not in frappe.get_roles(user):
        out.pop('historial_propietarios', None)
        out.pop('documentos_vehiculo', None)
    return out


@frappe.whitelist(allow_guest=False)
def actualizar_vehiculo(name, data):
    from taller_automotriz.taller_automotriz.www.api import actualizar_vehiculo as api_update
    return api_update(name, data)
