# BhaivaTech DVI launcher

A Frappe v16 custom app for The Divine Interiors ERP. The hook updates the Apps desktop for the configured demo user. App routes and access checks remain in Frappe and ERPNext.

The Dockerfile layers the app onto the pinned ERPNext image. Build it with `docker build -t bhaivatech/dv-erp:0.1.0 .` and use that image for the Frappe services. The Compose configurator should register the app directory in `sites/apps.txt`. Install with `bench --site SITE install-app bhaivatech_dvi`.

Set `bhaivatech_dvi_demo_user` to the exact demo login and `bhaivatech_dvi_logo_url` to the public URL path of the approved logo in the site's configuration. Clear the site cache after changing either value. Leaving the demo user unset disables the hook.

Verify the Apps desktop as the configured user and as an administrator. The demo should show the branded ERPNext tile and no Framework tile. This hook is presentational. Enforce and test business data access separately.
