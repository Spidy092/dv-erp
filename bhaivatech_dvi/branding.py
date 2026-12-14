import frappe
from frappe.utils import get_url_to_workspace


def apply_demo_launchers(bootinfo):
    demo_user = frappe.conf.get("bhaivatech_dvi_demo_user")
    if not demo_user or frappe.session.user != demo_user:
        return

    bootinfo["bhaivatech_dvi_theme"] = True
    logo = frappe.conf.get("bhaivatech_dvi_logo_url")
    navbar = bootinfo.get("navbar_settings")
    if logo and navbar is not None:
        if hasattr(navbar, "as_dict"):
            navbar = navbar.as_dict()
        bootinfo["navbar_settings"] = {**navbar, "app_logo": logo}

    workspace = (bootinfo.get("user") or {}).get("default_workspace")
    for app in bootinfo.get("app_data", []):
        if app.get("app_name") == "erpnext":
            app["app_title"] = "Divine ERP"
            if workspace:
                app["app_route"] = get_url_to_workspace(workspace["name"], workspace["public"])
            if logo:
                app["app_logo_url"] = logo
        elif app.get("app_name") == "frappe":
            app["on_apps_screen"] = False
