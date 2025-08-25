import json, os, frappe

def after_install():
    bundle_path = frappe.get_app_path("iso_qms", "iso_qms", "data", "bundle_all_in_one.json")
    if not os.path.exists(bundle_path):
        frappe.log_error("ISO QMS install", f"Bundle not found at {bundle_path}")
        return
    with open(bundle_path, "r", encoding="utf-8") as f:
        docs = json.load(f)
    for d in docs:
        try:
            if d.get("doctype") == "DocType":
                if frappe.db.exists("DocType", d.get("name")):
                    continue
            elif d.get("doctype") == "Workflow":
                if frappe.db.exists("Workflow", d.get("workflow_name")):
                    continue
            doc = frappe.get_doc(d)
            doc.insert(ignore_permissions=True)
        except Exception:
            frappe.log_error("ISO QMS install error", frappe.get_traceback())
    frappe.db.commit()
