from __future__ import annotations
import frappe


def asignar_tiempo_tecnico(tecnico, servicio, minutos):
    """Stub: record time spent for payroll integration."""
    frappe.logger().info(f"Asignar {minutos} minutos a {tecnico} por {servicio}")
