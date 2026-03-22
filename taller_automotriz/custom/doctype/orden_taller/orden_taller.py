from __future__ import annotations
import frappe
from frappe.model.document import Document
from taller_automotriz.taller.utils import get_employee_for_user, user_has_role


class OrdenTaller(Document):
    def validate(self):
        # basic state validation
        estados = ["Presupuestando", "Confirmada", "En Proceso", "Espera Repuestos", "Completada", "Entregada", "Facturada", "Cancelada"]
        if self.estado and self.estado not in estados:
            frappe.throw("Estado inválido de Orden Taller")

        # compute totals
        self.calcular_monto_total()

        # Auto-fill tecnico in diagnosticos from session user if missing
        emp = get_employee_for_user(None)
        if hasattr(self, 'diagnosticos') and self.diagnosticos:
            for d in self.diagnosticos:
                if not getattr(d, 'tecnico', None) and emp:
                    d.tecnico = emp

        # Auto-fill recomendado_por for servicios_recomendados
        if hasattr(self, 'servicios_recomendados') and self.servicios_recomendados:
            for s in self.servicios_recomendados:
                if not getattr(s, 'recomendado_por', None) and emp:
                    s.recomendado_por = emp

        # Authorization: only assigned technician or administrative roles may mark services as completed
        user = frappe.session.user
        for s in getattr(self, 'servicios_confirmados', []) or []:
            if getattr(s, 'estado_servicio', None) == 'Completado':
                tecnico = getattr(s, 'tecnico_asignado', None)
                if tecnico:
                    # permit if current user's employee matches tecnico or has admin roles
                    emp_user = get_employee_for_user(user)
                    allowed = emp_user == tecnico or user_has_role(user, 'ADMINISTRATIVO_TALLER') or user_has_role(user, 'System Manager') or user_has_role(user, 'RECEPCIONISTA_TALLER')
                    if not allowed:
                        frappe.throw('No estás autorizado para marcar este servicio como Completado')

    def calcular_monto_total(self):
        subtotal = 0
        if hasattr(self, 'repuestos') and self.repuestos:
            for r in self.repuestos:
                try:
                    subtotal += (r.precio or 0) * (r.cantidad or 0)
                except Exception:
                    pass
        # services may add amounts later (placeholder) - sum servicios_confirmados if present
        if hasattr(self, 'servicios_confirmados') and self.servicios_confirmados:
            for s in self.servicios_confirmados:
                try:
                    subtotal += (s.precio or 0) * (s.cantidad or 1)
                except Exception:
                    pass
        self.subtotal = subtotal
        self.total = subtotal

    def actualizar_estado(self, nuevo_estado: str):
        self.estado = nuevo_estado
        self.save()

    @frappe.whitelist()
    def crear_tarea_completar_items_borrador(self):
        # placeholder: create a ToDo or Task to complete items
        task = frappe.get_doc({
            "doctype": "Task",
            "subject": f"Completar items OT {self.name}",
            "status": "Open"
        })
        task.insert(ignore_permissions=True)
        return task.name

    def as_public_dict(self, user=None):
        """Return a dict representation with sensitive fields masked according to role.

        Mecánicos no ven campos financieros ni facturas asociadas.
        """
        user = user or frappe.session.user
        data = self.as_dict()
        roles = frappe.get_roles(user)
        if 'MECÁNICO_TALLER' in roles:
            for f in ['subtotal', 'total', 'monto_total', 'saldo_pendiente', 'factura_asociada']:
                if f in data:
                    data.pop(f, None)
        return data


def on_submit(doc, method=None):
    # placeholder: link to stock/reservations etc.
    # If this OT references a Quotation, link back for traceability
    try:
        if getattr(doc, 'cotizacion', None):
            cot = frappe.get_doc('Quotation', doc.cotizacion)
            cot.db_set('orden_taller_asociada', doc.name)
    except Exception:
        frappe.log_error('Error linking quotation to Orden Taller', 'taller_automotriz')
