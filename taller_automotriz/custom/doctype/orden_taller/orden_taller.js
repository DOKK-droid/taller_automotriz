frappe.ui.form.on('Orden Taller', {
    refresh: function(frm) {
        // show buttons according to estado
        if (frm.doc.estado === 'Presupuestando') {
            frm.add_custom_button('Confirmar OT', function() {
                frm.set_value('estado', 'Confirmada');
                frm.save();
            });
        }
    }
});

// Auto-fill technician in child table rows where appropriate (best-effort UX)
frappe.ui.form.on('Orden Taller', {
    onload_post_render: function(frm) {
        frappe.call({
            method: 'taller_automotriz.taller.utils.get_employee_for_user'
        }).then(r => {
            frm._current_employee = r.message;
        });
    }
});

frappe.ui.form.on('Diagnosticos Orden', {
    // when a new child row is added, set tecnico if available
    tecnico: function(frm, cdt, cdn) {
        // no-op: field exists and can be edited manually
    }
});
