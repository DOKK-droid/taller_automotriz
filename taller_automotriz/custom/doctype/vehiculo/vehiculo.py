from __future__ import annotations
import frappe
from frappe import _
from frappe.model.document import Document


class Vehiculo(Document):
    def validate(self):
        # Patente unique check
        if self.patente:
            exists = frappe.db.exists("Vehículo", {"patente": self.patente, "name": ["!=", self.name or ""]})
            if exists:
                frappe.throw(f"La patente {self.patente} ya existe.")

        # VIN uniqueness if provided
        if getattr(self, "vin_chasis", None):
            exists = frappe.db.exists("Vehículo", {"vin_chasis": self.vin_chasis, "name": ["!=", self.name or ""]})
            if exists:
                frappe.throw("VIN/Chasis ya registrado en otro vehículo.")

        # Año range
        import datetime
        year = getattr(self, "anio", None)
        if year:
            current = datetime.datetime.now().year
            if year < 1950 or year > current + 1:
                frappe.throw("Año fuera de rango (1950 - siguiente año).")

        # Modelo must belong to Marca if both provided
        if getattr(self, 'modelo', None) and getattr(self, 'marca', None):
            try:
                modelo_doc = frappe.get_doc('Modelo Vehiculo', self.modelo)
                if modelo_doc.marca and modelo_doc.marca != self.marca:
                    frappe.throw(_('El modelo seleccionado no pertenece a la marca indicada.'))
            except Exception:
                # if model doc missing, ignore here; creation may happen later
                pass

    def before_save(self):
        # Ensure kilometraje non-negative
        if getattr(self, "kilometraje", None) is not None and self.kilometraje < 0:
            frappe.throw("Kilometraje no puede ser negativo.")

    @frappe.whitelist()
    def actualizar_kilometraje(self, nuevo_km: int):
        nuevo_km = int(nuevo_km)
        if nuevo_km < (self.kilometraje or 0):
            frappe.throw("El nuevo kilometraje no puede ser menor al registrado.")
        self.kilometraje = nuevo_km
        self.save()

    def actualizar_historial_propietarios(self):
        # Create an entry in historial_propietarios child table when owner changes.
        try:
            # expecting fields: empresa_propietaria, contacto_propietario
            if not hasattr(self, 'historial_propietarios'):
                return
            last = None
            for h in reversed(self.historial_propietarios or []):
                if not h.fecha_hasta:
                    last = h
                    break
            if last:
                last.fecha_hasta = frappe.utils.nowdate()
            # add new current owner record
            nuevo = {
                'customer': self.empresa_propietaria,
                'contacto': getattr(self, 'contacto_propietario', None),
                'fecha_desde': frappe.utils.nowdate(),
                'fecha_hasta': None,
                'kilometraje_transferencia': self.kilometraje or 0
            }
            self.append('historial_propietarios', nuevo)
        except Exception:
            frappe.log_error('Error actualizando historial de propietarios', 'taller_automotriz')

    @staticmethod
    @frappe.whitelist(allow_guest=True)
    def crear_desde_web(data):
        """Create a Vehículo from web payload. `data` can be JSON string or dict.

        Returns the new Vehículo name. New vehicles created via web are set to 'Borrador'.
        """
        import json
        if isinstance(data, str):
            data = json.loads(data)
        v = frappe.new_doc('Vehículo')
        v.patente = data.get('patente')
        v.marca = data.get('marca')
        v.modelo = data.get('modelo')
        v.anio = data.get('anio')
        v.kilometraje = data.get('kilometraje') or 0
        v.origen_creacion = 'Web'
        v.estado = 'Borrador'
        v.insert(ignore_permissions=True)
        return v.name

