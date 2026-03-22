// Portal Garage frontend: fetch and render vehicles and orders
document.addEventListener('DOMContentLoaded', function() {
    if (document.getElementById('taller-vehiculos')) {
        renderVehiculos();
    }
    if (document.getElementById('taller-ordenes')) {
        renderOrdenes();
    }
});

function renderVehiculos() {
    frappe.call({
        method: 'taller_automotriz.taller_automotriz.www.portal.mis_vehiculos',
        callback: function(r) {
            const mount = document.getElementById('taller-vehiculos');
            mount.innerHTML = '';
            if (!r || !r.message || !r.message.length) {
                mount.innerHTML = '<p class="taller-quiet">No hay vehículos registrados.</p>';
                return;
            }
            const grid = document.createElement('div'); grid.className='taller-grid';
            r.message.forEach(v => {
                const card = document.createElement('div'); card.className='taller-card';
                card.innerHTML = `<h4>${v.patente || v.name}</h4><div class="taller-quiet">${v.marca || ''} ${v.modelo || ''} • ${v.anio || ''}</div><div style="margin-top:8px"><a href="#" class="taller-cta" onclick="viewVehiculo('${v.name}')">Ver</a></div>`;
                grid.appendChild(card);
            });
            mount.appendChild(grid);
        }
    });
}

function renderOrdenes() {
    frappe.call({
        method: 'taller_automotriz.taller_automotriz.www.portal.mis_ordenes',
        callback: function(r) {
            const mount = document.getElementById('taller-ordenes');
            mount.innerHTML = '';
            if (!r || !r.message || !r.message.length) {
                mount.innerHTML = '<p class="taller-quiet">No hay órdenes.</p>';
                return;
            }
            const grid = document.createElement('div'); grid.className='taller-grid';
            r.message.forEach(o => {
                const card = document.createElement('div'); card.className='taller-card';
                card.innerHTML = `<h4>OT: ${o.name}</h4><div class="taller-quiet">Vehículo: ${o.vehiculo || ''} • Estado: ${o.estado || ''}</div>`;
                grid.appendChild(card);
            });
            mount.appendChild(grid);
        }
    });
}

function viewVehiculo(name) {
    // simple detail view — fetch and alert for now
    frappe.call({
        method: 'taller_automotriz.taller_automotriz.www.portal.detalle_vehiculo',
        args: { name: name },
        callback: function(r) {
            if (r && r.message) {
                const v = r.message;
                const html = `<h3>${v.patente}</h3><p>${v.marca || ''} ${v.modelo || ''} • ${v.anio || ''}</p><p>${v.kilometraje} km</p>`;
                const win = window.open('', '_blank');
                win.document.body.innerHTML = html;
            }
        }
    });
}
