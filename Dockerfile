ARG ERPNEXT_IMAGE=frappe/erpnext@sha256:66f598e3a74c0daf05696974c7c8e96878e022a3d610fab13762e9ba85bc8316
FROM ${ERPNEXT_IMAGE}

USER root
WORKDIR /home/frappe/frappe-bench
COPY --chown=frappe:root bhaivatech_dvi/ apps/bhaivatech_dvi/bhaivatech_dvi/
RUN env/bin/python -c "import pathlib, site; (pathlib.Path(site.getsitepackages()[0]) / 'bhaivatech_dvi.pth').write_text(str(pathlib.Path('apps/bhaivatech_dvi').resolve()) + chr(10))"
USER frappe
