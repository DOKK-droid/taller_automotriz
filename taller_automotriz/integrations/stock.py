
from __future__ import annotations
import frappe
from frappe.utils import nowdate


def reservar_items_para_ot(orden_name: str):
    """Reserve items in stock for an Orden Taller by creating a Material Request.

    This implementation creates a Material Request (type: 'Purchase') with the items
    declared in the Orden Taller's `repuestos` table. The function is idempotent: if
    a MR with reference_to_orden exists it will return it instead of creating another.
    """
    orden = frappe.get_doc('Orden Taller', orden_name)

    # Check for existing MR linked to this OT
    existing = frappe.get_all('Material Request', filters={'naming_series': ['like', 'MR-%'], 'material_request_type': 'Purchase', 'requested_for': orden_name}, fields=['name'])
    if existing:
        return existing[0].name

    items = []
    if hasattr(orden, 'repuestos') and orden.repuestos:
        for r in orden.repuestos:
            if (r.origen_repuesto or '') == 'Comprar Proveedor':
                items.append({
                    'item_code': r.repuesto,
                    'qty': r.cantidad or 1,
                })

    if not items:
        return None

    mr = frappe.new_doc('Material Request')
    mr.material_request_type = 'Purchase'
    mr.transaction_date = nowdate()
    mr.requested_for = orden_name
    for it in items:
        mr.append('items', it)
    try:
        mr.insert(ignore_permissions=True)
        return mr.name
    except Exception as e:
        frappe.log_error(message=str(e), title='taller_automotriz: reservar_items_para_ot')
        raise

