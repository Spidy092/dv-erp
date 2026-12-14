function brandDivineLogin() {
	const name = "The Divine Interiors ERP";
	const heading = document.querySelector(".for-login .page-card-head h4");
	const logo = document.querySelector(".for-login .page-card-head .app-logo");
	if (heading) heading.textContent = name;
	if (logo) {
		logo.src = "/files/bhaivatech-b-mark.svg";
		logo.alt = "BhaivaTech";
	}
	document.title = `Sign In | ${name}`;
}

if (window.location.pathname.replace(/\/$/, "") === "/login") {
	if (document.readyState === "loading") {
		document.addEventListener("DOMContentLoaded", brandDivineLogin, { once: true });
	} else {
		brandDivineLogin();
	}
}
