import frappe
import unittest


class TestVehiculo(unittest.TestCase):
    def test_patente_unica(self):
        v = frappe.get_doc({
            'doctype': 'Vehículo',
            'patente': 'TEST1234'
        })
        v.insert(ignore_permissions=True)
        with self.assertRaises(Exception):
            v2 = frappe.get_doc({'doctype':'Vehículo','patente':'TEST1234'})
            v2.insert(ignore_permissions=True)
