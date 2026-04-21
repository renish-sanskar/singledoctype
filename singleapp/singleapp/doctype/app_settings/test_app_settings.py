# Copyright (c) 2026, renish and Contributors
# See license.txt

import frappe
from frappe.tests import IntegrationTestCase


class TestAppSettings(IntegrationTestCase):
	def test_default_values(self):
		settings = frappe.get_single("App Settings")
		self.assertIsNotNone(settings)
