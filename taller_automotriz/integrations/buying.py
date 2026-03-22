
from __future__ import annotations
import frappe
from frappe.utils import nowdate


def crear_material_request(items, proveedor=None):
    """Create a Material Request for given items.

    `items` is expected to be a list of dicts: [{ 'item_code': 'XYZ', 'qty': 1 }, ...]
    Returns the created Material Request name.
    """
    if not items:
        return None

    mr = frappe.new_doc('Material Request')
    mr.material_request_type = 'Purchase'
    mr.transaction_date = nowdate()
    for it in items:
        mr.append('items', {
            'item_code': it.get('item_code'),
            'qty': it.get('qty') or 1
        })

    mr.insert(ignore_permissions=True)
    return mr.name


def crear_purchase_order_de_material_request(mr_name, proveedor=None):
    """Convert Material Request into a Purchase Order (basic flow).

    This creates a PO with the same items and links it to the MR.
    """
    mr = frappe.get_doc('Material Request', mr_name)
    po = frappe.new_doc('Purchase Order')
    po.transaction_date = mr.transaction_date
    if proveedor:
        po.supplier = proveedor
    for it in mr.items:
        po.append('items', {
            'item_code': it.item_code,
            'qty': it.qty
        })
    po.insert(ignore_permissions=True)
    return po.name

