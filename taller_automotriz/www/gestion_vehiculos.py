import frappe
from frappe import _


def get_context(context):
    if frappe.session.user == "Guest":
        frappe.throw(_("Debe iniciar sesion"), frappe.PermissionError)

    customer = frappe.db.get_value("Customer", {"user": frappe.session.user}, "name")
    context.customer = customer

    if not customer:
        context.vehiculos = []
        return context

    context.vehiculos = frappe.get_all(
        "Vehiculo",
        fields=["name", "patente", "marca", "modelo", "anio", "estado"],
        filters={"owner": frappe.session.user},
        order_by="modified desc",
    )
    return context

