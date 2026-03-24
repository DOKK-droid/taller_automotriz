import frappe
import json
from pathlib import Path

def execute():
    file_path = Path(frappe.get_app_path("taller_automotriz")) / "fixs_old" / "tipo_servicio_full.json"
    if not file_path.exists():
        return

    with open(file_path, "r", encoding="utf-8") as f:
        docs = json.load(f)

    for data in docs:
        # Mapear los campos del JSON al DocType
        doc_data = {
            "doctype": "Tipo Servicio Taller",
            "nombre": data.get("name"),
            "is_root": data.get("is_root", 0),
            "descripcion": data.get("descripcion", ""),
            "parent": data.get("parent")
        }
        # Eliminar campos None
        doc_data = {k: v for k, v in doc_data.items() if v is not None}
        
        nombre = doc_data.get("nombre")
        if frappe.db.exists("Tipo Servicio Taller", nombre):
            continue
        doc = frappe.get_doc(doc_data)
        doc.insert(ignore_permissions=True)

    frappe.db.commit()
