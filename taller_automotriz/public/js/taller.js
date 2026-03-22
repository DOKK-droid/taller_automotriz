// Minimal Desk helpers for Taller Automotriz
frappe.ready(function() {
    // Add a quick link in the navbar when Desk loads (non-intrusive)
    try {
        if (frappe && frappe.pages) {
            // noop for now; available for future enhancements
        }
    } catch (e) {
        console.error('taller.js init error', e);
    }
});

// Helper: open portal garage in new tab
function openPortalGarage() {
    window.open('/portal_garage', '_blank');
}
