Framework y Stack: Frappe Framework v16. Lenguajes principales: Python (Backend), JavaScript (Client Scripts), base de datos MariaDB o PostgreSQL.
Arquitectura: Todo el desarrollo debe ocurrir de forma aislada dentro de la app personalizada (ej. apps/taller_automotriz/). Regla de oro: Prohibido modificar el núcleo de apps/frappe/.
estructura de proyecto o similar (no confundir work order con orden de taller)
apps/
└── taller_automotriz/
    ├── __init__.py
    ├── hooks.py
    ├── README.md
    ├── requirements.txt
    ├── config/
    │   ├── __init__.py
    │   ├── desktop.py
    │   ├── docs.py
    │   └── taller.py
    ├── custom/
    │   ├── __init__.py
    │   ├── doctype/
    │   │   ├── vehiculo/
    │   │   │   ├── vehiculo.py
    │   │   │   ├── vehiculo.json
    │   │   │   ├── vehiculo.js
    │   │   │   └── vehiculo_list.js
    │   │   ├── marca_vehiculo/
    │   │   │   ├── marca_vehiculo.py
    │   │   │   ├── marca_vehiculo.json
    │   │   │   └── marca_vehiculo.js
    │   │   ├── modelo_vehiculo/
    │   │   │   ├── modelo_vehiculo.py
    │   │   │   ├── modelo_vehiculo.json
    │   │   │   └── modelo_vecnulo.js
    │   │   ├── tipo_servicio_taller/
    │   │   │   ├── tipo_servicio_taller.py
    │   │   │   ├── tipo_servicio_taller.json
    │   │   │   ├── tipo_servicio_taller.js
    │   │   │   └── tipo_servicio_taller_tree.js
    │   │   ├── especializacion_tecnico/
    │   │   │   ├── especializacion_tecnico.py
    │   │   │   ├── especializacion_tecnico.json
    │   │   │   └── especializacion_tecnico.js
    │   │   ├── programa_mantenimiento_vehiculo/
    │   │   │   ├── programa_mantenimiento_vehiculo.py
    │   │   │   ├── programa_mantenimiento_vehiculo.json
    │   │   │   └── programa_mantenimiento_vehiculo.js
    │   │   ├── orden_taller/
    │   │   │   ├── orden_taller.py
    │   │   │   ├── orden_taller.json
    │   │   │   ├── orden_taller.js
    │   │   │   ├── orden_taller_calendar.js
    │   │   │   └── orden_taller_list.js
    │   │   ├── tarea_completar_item/
    │   │   │   ├── tarea_completar_item.py
    │   │   │   ├── tarea_completar_item.json
    │   │   │   └── tarea_completar_item.js
    │   │   └── configuracion_taller/
    │   │       ├── configuracion_taller.py
    │   │       ├── configuracion_taller.json
    │   │       └── configuracion_taller.js
    ├── public/
    │   ├── css/
    │   │   ├── taller.css
    │   │   └── portal_garage.css
    │   ├── js/
    │   │   ├── taller.js
    │   │   ├── portal_garage.js
    │   │   └── vehiculo_web.js
    │   └── images/
    │       └── icons/
    ├── templates/
    │   ├── pages/
    │   │   ├── portal_garage.html
    │   │   ├── solicitud_vehiculo.html
    │   │   └── seguimiento_orden.html
    │   ├── includes/
    │   │   ├── vehiculo_card.html
    │   │   └── orden_taller_card.html
    │   └── print_formats/
    │       ├── orden_taller.html
    │       └── cotizacion_taller.html
    ├── www/
    │   ├── portal_garage/
    │   │   ├── index.html
    │   │   ├── vehiculos.html
    │   │   ├── ordenes.html
    │   │   ├── cotizaciones.html
    │   │   └── mantenimientos.html
    │   └── solicitud_vehiculo/
    │       └── index.html
    ├── fixtures/
    │   ├── item_group.json
    │   ├── warehouse.json
    │   ├── cost_center.json
    │   ├── role.json
    │   ├── custom_field.json
    │   ├── property_setter.json
    │   └── workspace.json
    ├── locales/
    │   └── es/
    │       └── LC_MESSAGES/
    │           └── taller_automotriz.po
    └── reports/
        ├── reporte_eficiencia_tecnicos.py
        ├── reporte_rentabilidad_servicios.py
        └── reporte_stock_critico.json
apps del ecosistema
frappe             16.12.0   version-16
erpnext            16.9.1    version-16
hrms               16.4.3    version-16
payments           0.0.1     develop
crm                2.0.0-dev develop
raven              2.8.7     develop
nl_piece_rate_pay  0.0.1     develop
frappe_whatsapp    1.0.12    master
frappe_appointment 0.0.1     copilot/fix-cannot-import-generic-main
webshop            0.0.1     develop
Filosofía "DocType-First": La interfaz, la estructura de bdd y la API deben generarse a partir de los DocTypes. El agente no debe intentar crear o alterar tablas SQL de forma manual 
LISTA JERÁRQUICA DE TIPOS DE SERVICIO TALLER (parcial)
Nivel 1: DIAGNÓSTICOS Y VERIFICACIONES
├── Nivel 2: Diagnóstico General
│   ├── Nivel 3: Escaneo Computarizado
│   ├── Nivel 3: Prueba de Compresión
│   ├── Nivel 3: Verificación de Emisiones
│   └── Nivel 3: Inspección Visual Completa
├── Nivel 2: Diagnóstico Específico
│   ├── Nivel 3: Diagnóstico Eléctrico
│   ├── Nivel 3: Diagnóstico de Motor
│   ├── Nivel 3: Diagnóstico de Transmisión
│   └── Nivel 3: Diagnóstico de Frenos
└── Nivel 2: Verificación de Sistemas
    ├── Nivel 3: Verificación de Suspensión
    ├── Nivel 3: Verificación de Dirección
    └── Nivel 3: Verificación de Climatización
Nivel 1: MANTENIMIENTO PREVENTIVO
├── Nivel 2: Cambio de Fluidos
│   ├── Nivel 3: Cambio de Aceite y Filtro
│   ├── Nivel 3: Cambio de Líquido de Frenos
│   ├── Nivel 3: Cambio de Líquido de Dirección
│   ├── Nivel 3: Cambio de Líquido Refrigerante
│   └── Nivel 3: Cambio de Líquido de Transmisión
├── Nivel 2: Cambio de Filtros
│   ├── Nivel 3: Filtro de Aire del Motor
│   ├── Nivel 3: Filtro de Combustible
│   ├── Nivel 3: Filtro de Habitáculo
│   └── Nivel 3: Filtro de Aceite
└── Nivel 2: Mantenimiento Programado por Kilometraje
    ├── Nivel 3: Revisión 10.000 km
    ├── Nivel 3: Revisión 20.000 km
    ├── Nivel 3: Revisión 40.000 km
    ├── Nivel 3: Revisión 60.000 km
    └── Nivel 3: Revisión 100.000 km
Nivel 1: TREN DELANTERO
├── Nivel 2: Suspensión Delantera
│   ├── Nivel 3: Cambio de Amortiguadores Delanteros
│   ├── Nivel 3: Cambio de Rótulas
│   ├── Nivel 3: Cambio de Terminales
│   ├── Nivel 3: Cambio de Brazos Oscilantes
│   └── Nivel 3: Cambio de Barras Estabilizadoras
├── Nivel 2: Dirección
│   ├── Nivel 3: Alineación (simple)
│   ├── Nivel 3: Alineación (completa)
│   ├── Nivel 3: Balanceo de Ruedas
│   ├── Nivel 3: Cambio de Caja de Dirección
│   ├── Nivel 3: Cambio de Cremallera
│   └── Nivel 3: Cambio de Bomba de Dirección
└── Nivel 2: Frenos Delanteros
    ├── Nivel 3: Cambio de Pastillas de Freno
    ├── Nivel 3: Cambio de Discos de Freno
    ├── Nivel 3: Cambio de Calipers
    ├── Nivel 3: Rectificación de Discos
    └── Nivel 3: Purga de Sistema de Frenos
Nivel 1: TREN TRASERO
├── Nivel 2: Suspensión Trasera
│   ├── Nivel 3: Cambio de Amortiguadores Traseros
│   ├── Nivel 3: Cambio de Muelles/Resortes
│   ├── Nivel 3: Cambio de Barra Estabilizadora
│   └── Nivel 3: Cambio de Silentblocks
├── Nivel 2: Frenos Traseros
│   ├── Nivel 3: Cambio de Pastillas (tambor)
│   ├── Nivel 3: Cambio de Zapatas
│   ├── Nivel 3: Cambio de Tambores
│   ├── Nivel 3: Rectificación de Tambores
│   └── Nivel 3: Cambio de Cilindros de Rueda
└── Nivel 2: Diferencial y Transmisión
    ├── Nivel 3: Cambio de Aceite Diferencial
    ├── Nivel 3: Reparación de Diferencial
    └── Nivel 3: Cambio de Palieres
Nivel 1: MOTOR
├── Nivel 2: Sistema de Distribución
│   ├── Nivel 3: Cambio de Correa de Distribución
│   ├── Nivel 3: Cambio de Cadena de Distribución
│   ├── Nivel 3: Cambio de Tensores y Poleas
│   └── Nivel 3: Cambio de Bomba de Agua
├── Nivel 2: Sistema de Encendido
│   ├── Nivel 3: Cambio de Bujías
│   ├── Nivel 3: Cambio de Bobinas de Encendido
│   ├── Nivel 3: Cambio de Cables de Bujía
│   └── Nivel 3: Cambio de Distribuidor (si aplica)
└── Nivel 2: Sistema de Inyección y Combustible
    ├── Nivel 3: Limpieza de Inyectores
    ├── Nivel 3: Cambio de Bomba de Combustible
    ├── Nivel 3: Cambio de Filtro de Combustible
    ├── Nivel 3: Cambio de Sensor de Oxígeno
    └── Nivel 3: Cambio de Bomba de Alta Presión (diésel)
Nivel 1: GOMERÍA
├── Nivel 2: Reparación de Cubiertas
│   ├── Nivel 3: Reparación de Ponchadura (parche interno)
│   ├── Nivel 3: Reparación de Cortes
│   ├── Nivel 3: Cambio de Válvulas
│   └── Nivel 3: Balanceo Específico (post-reparación)
├── Nivel 2: Cambio y Rotación de Cubiertas
│   ├── Nivel 3: Montaje y Balanceo (nuevas cubiertas)
│   ├── Nivel 3: Rotación de Cubiertas (4 ruedas)
│   ├── Nivel 3: Rotación de Cubiertas (5 ruedas)
│   └── Nivel 3: Alineación Post-Cambio
└── Nivel 2: Servicios Especializados de Gomería
    ├── Nivel 3: Nitrógeno en Cubiertas
    ├── Nivel 3: Reparación de Llantas
    └── Nivel 3: Pintura de Llantas
Nivel 1: ELECTRICIDAD Y ELECTRÓNICA
├── Nivel 2: Batería y Sistema de Carga
│   ├── Nivel 3: Cambio de Batería
│   ├── Nivel 3: Carga de Batería
│   ├── Nivel 3: Cambio de Alternador
│   └── Nivel 3: Cambio de Regulador de Voltaje
├── Nivel 2: Sistema de Arranque
│   ├── Nivel 3: Cambio de Motor de Arranque
│   └── Nivel 3: Cambio de Solenoide
└── Nivel 2: Iluminación y Accesorios Eléctricos
    ├── Nivel 3: Cambio de Lámparas (bajas, altas, direccionales)
    ├── Nivel 3: Reparación de Circuitos Eléctricos
    ├── Nivel 3: Instalación de Luces Adicionales
    └── Nivel 3: Reparación de Cierre Centralizado
tambien se tiene planeado la integracion web del portal cliente para la gestion de vehiculos y presupuestos web
bdd: Usar Query Builder de Frappe (frappe.qb) o los métodos del ORM (frappe.get_doc(), frappe.db.get_value()). Cero inyecciones de SQL crudo (frappe.db.sql) a menos que sea una consulta hipercompleja para un reporte
Lógica de Negocio (Python): Mantener los controladores limpios. Usar siempre los Hooks del ciclo de vida del documento
Scripts de Cliente (JavaScript): Usar exclusivamente la API estándar de Frappe (frappe.ui.form.on, frappe.call, frappe.msgprint)
Internacionalización: Envolver siempre las cadenas de texto del backend y frontend en el método de traducción _("texto")