if (window.location.pathname.replace(/\/$/, "") === "/login") {
	document.addEventListener("DOMContentLoaded", () => {
		const name = "The Divine Interiors ERP";
		const heading = document.querySelector(".for-login .page-card-head h4");
		if (heading) heading.textContent = name;
		document.title = `Sign In | ${name}`;
	});
}
