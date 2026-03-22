from __future__ import annotations
import frappe
from frappe.utils import nowdate


def crear_ot_desde_cita(appointment_name: str):
    """Convert an Appointment into an Orden Taller with basic fields copied.

    Returns the created Orden Taller name.
    """
    appt = frappe.get_doc('Appointment', appointment_name)
    ot = frappe.new_doc('Orden Taller')
    # map sensible fields if present
    ot.vehiculo = appt.get('reference_name') if appt.get('reference_doctype') == 'Vehículo' else None
    ot.cliente = appt.contact_email or appt.customer or appt.customer_name
    ot.fecha_ingreso = appt.starts_on or nowdate()
    ot.estado = 'Presupuestando'
    ot.insert(ignore_permissions=True)
    return ot.name

