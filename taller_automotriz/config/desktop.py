from __future__ import annotations

def get_data():
    return {
        "Taller Automotriz": {
            "color": "grey",
            "icon": "octicon octicon-tools",
            "type": "module",
            "label": "Taller Automotriz",
            "items": [
                {"type": "doctype", "name": "Orden Taller"},
                {"type": "doctype", "name": "Vehículo"},
                {"type": "doctype", "name": "Tipo Servicio Taller"},
                {"type": "doctype", "name": "Programa Mantenimiento Vehiculo"}
            ]
        }
    }
