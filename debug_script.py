
import frappe
import sys
import os

try:
    frappe.init(site="localhost", sites_path="/home/frappe/frappe-bench/sites")
    frappe.connect()

    print("--- ENVIRONMENT ---")
    app_path = frappe.get_app_path("phd_management")
    print(f"App Path: {app_path}")
    
    modules_txt = os.path.join(app_path, "modules.txt")
    print(f"modules.txt path: {modules_txt}")
    if os.path.exists(modules_txt):
        print(f"modules.txt exists. Size: {os.path.getsize(modules_txt)}")
        with open(modules_txt, "r") as f:
            print(f"Content: {f.read()!r}")
    else:
        print("modules.txt DOES NOT EXIST")

    print(f"Listing app directory: {os.listdir(app_path)}")
    
    module_dir = os.path.join(app_path, "phd_management")
    if os.path.exists(module_dir):
         print(f"Module directory exists: {os.listdir(module_dir)}")
         print(f"__init__.py exists? {os.path.exists(os.path.join(module_dir, '__init__.py'))}")
    else:
         print(f"Module directory phd_management NOT FOUND in {app_path}")

    print("--- MODULE LIST CHECK ---")
    mods = frappe.get_module_list("phd_management")
    print(f"frappe.get_module_list('phd_management'): {mods}")

except Exception as e:
    import traceback
    traceback.print_exc()
