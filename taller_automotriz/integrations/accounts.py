from __future__ import annotations
import frappe
from frappe.utils import nowdate


def crear_factura_para_ot(orden_name: str, with_invoice: bool = True):
    """Create a Sales Invoice from an Orden Taller or a Payment Entry if without invoice.

    Returns the created document name.
    """
    orden = frappe.get_doc('Orden Taller', orden_name)

    if with_invoice:
        si = frappe.new_doc('Sales Invoice')
        si.customer = orden.cliente or frappe.db.get_value('Vehículo', orden.vehiculo, 'empresa_propietaria')
        si.posting_date = nowdate()
        # add repuestos as items
        if hasattr(orden, 'repuestos') and orden.repuestos:
            for r in orden.repuestos:
                si.append('items', {
                    'item_code': r.repuesto,
                    'qty': r.cantidad or 1,
                    'rate': r.precio or 0
                })
        # services could be items too; for brevity only repuestos are added now
        si.insert(ignore_permissions=True)
        si.submit()
        # link
        orden.db_set('factura_asociada', si.name)
        return si.name
    else:
        # create Payment Entry (simplified)
        pe = frappe.new_doc('Payment Entry')
        pe.payment_type = 'Receive'
        pe.party_type = 'Customer'
        pe.party = orden.cliente or frappe.db.get_value('Vehículo', orden.vehiculo, 'empresa_propietaria')
        pe.paid_amount = orden.total or orden.subtotal or 0
        pe.posting_date = nowdate()
        pe.insert(ignore_permissions=True)
        pe.submit()
        return pe.name

