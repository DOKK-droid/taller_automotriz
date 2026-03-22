function submitVehiculoForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return;
    const data = {};
    new FormData(form).forEach((v,k) => data[k] = v);
    // First create the Vehículo record server-side
    frappe.call({
        method: 'taller_automotriz.taller_automotriz.www.portal.crear_vehiculo_web',
        args: { data: JSON.stringify(data) },
        callback: function(r) {
            if (r && r.message) {
                const docname = r.message;
                // Handle file uploads if present
                const fotoPrincipal = form.querySelector('input[name="foto_principal"]');
                const fotosAdicionales = form.querySelector('input[name="fotos_adicionales"]');
                const uploads = [];
                if (fotoPrincipal && fotoPrincipal.files && fotoPrincipal.files.length) {
                    uploads.push(uploadFileToDoc(fotoPrincipal.files[0], 'Vehículo', docname));
                }
                if (fotosAdicionales && fotosAdicionales.files && fotosAdicionales.files.length) {
                    for (let i=0;i<fotosAdicionales.files.length;i++) {
                        uploads.push(uploadFileToDoc(fotosAdicionales.files[i], 'Vehículo', docname));
                    }
                }
                Promise.all(uploads).then(() => {
                    alert('Vehículo creado: ' + docname);
                    form.reset();
                }).catch(() => {
                    alert('Vehículo creado: ' + docname + ' (error subiendo archivos)');
                });
            } else {
                alert('Error creando vehículo');
            }
        }
    });
}

function uploadFileToDoc(file, doctype, docname) {
    const fd = new FormData();
    fd.append('file', file);
    fd.append('doctype', doctype);
    fd.append('docname', docname);
    fd.append('is_private', '0');

    return fetch('/api/method/upload_file', {
        method: 'POST',
        body: fd,
        credentials: 'same-origin'
    }).then(r => r.json()).then(resp => {
        if (resp && resp.message && resp.message.file_url) return resp.message.file_url;
        throw new Error('upload_failed');
    });
}
