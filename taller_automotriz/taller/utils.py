from __future__ import annotations
import frappe


def get_employee_for_user(user: str | None = None):
    """Return Employee.name for given User or current session user, or None."""
    user = user or frappe.session.user
    if not user or user == 'Guest':
        return None
    emp = frappe.db.get_value('Employee', {'user_id': user}, 'name')
    return emp


def user_has_role(user: str | None, role: str) -> bool:
    user = user or frappe.session.user
    try:
        return role in frappe.get_roles(user)
    except Exception:
        return False
