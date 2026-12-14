import frappe


def apply_demo_launchers(bootinfo):
    demo_user = frappe.conf.get("bhaivatech_dvi_demo_user")
    if not demo_user or frappe.session.user != demo_user:
        return

    logo = frappe.conf.get("bhaivatech_dvi_logo_url")
    if logo and bootinfo.get("navbar_settings") is not None:
        bootinfo["navbar_settings"] = {**bootinfo["navbar_settings"], "app_logo": logo}

    for app in bootinfo.get("app_data", []):
        if app.get("app_name") == "erpnext":
            app["app_title"] = "Divine ERP"
            if logo:
                app["app_logo_url"] = logo
        elif app.get("app_name") == "frappe":
            app["on_apps_screen"] = False
