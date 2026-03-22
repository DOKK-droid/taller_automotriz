frappe.ready(() => {
    const route = window.location.pathname || "";
    if (route.includes("gestion_vehiculos") || route.includes("mis_vehiculos")) {
        console.log("Portal gestion vehiculos activo");
    }
});

