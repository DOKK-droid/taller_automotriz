
PROMPT
  Desarrollar una aplicación personalizada para ERPNext v16 especializada en gestión integral de talleres automotrices. El sistema debe manejar desde la administración de vehículos y clientes hasta la gestión completa de órdenes de taller, con enfoque en protección de datos del cliente para el área de taller, gestión inteligente de repuestos (con o sin stock inicial) y flujos de trabajo triangulares con proveedores.
Módulos a integrar: Accounts, Stock, Buying, CRM, HR, Manufacturing (solo para futuras expansiones)
1. GESTIÓN DE VEHÍCULOS - ESTRUCTURA COMPLETA
Doctype Principal: Vehículo
# === CAMPOS PRINCIPALES (OBLIGATORIOS) ===
- patente: Data (Unique, validación formato local automático)
- vin_chasis: Data (Unique, opcional)
- marca: Link → Doctype personalizado "Marca Vehículo"
- modelo: Link → Doctype personalizado "Modelo Vehículo" (dependiente de marca)
- año_fabricacion: Int (Range: 1950-actual+1)
- color: Data 
- kilometraje_actual: Float (actualizado automáticamente en cada OT)
- tipo_uso: Select ["Particular", "Comercial", "Flota"] ← SEGÚN USO REAL

# === PROPIEDAD Y CLASIFICACIÓN ===
- empresa_propietaria: Link → Customer (Obligatorio SI tipo_uso = "Comercial" o "Flota")
- contacto_propietario: Link → Contact
  * REGLA: Si tipo_uso = "Particular" → auto-completar con contacto principal del Customer
  * REGLA: Si tipo_uso = "Comercial/Flota" → selección manual entre contactos de la empresa
- categoria_vehiculo: Select ["Automóvil", "Camioneta", "Camión", "Motocicleta", "Otros"]
- segmento: Select ["Económico", "Medio", "Premium", "Deportivo"] ← Para tarifas diferenciadas

# === ESTADO Y VALIDACIÓN ===
- estado_vehiculo: Select ["Borrador", "Activo", "Inactivo", "Baja"]
- origen_creacion: Select ["Taller", "Web", "POS", "Migración"]
- fecha_validacion: Date (se establece al pasar de "Borrador" a "Activo")
- usuario_validador: Link → User (quien validó el vehículo)

# === DATOS TÉCNICOS ESTRUCTURADOS ===
- combustible: Select ["Nafta", "Diesel", "Eléctrico", "Híbrido", "GNC", "Otros"]
- transmision: Select ["Manual", "Automática", "CVT", "Semi-automática"]
- cilindrada: Float (ej: 1.6, 2.0)
- potencia: Float (ej: 110, 150)
- tipo_motor: Select ["4 cilindros", "6 cilindros", "8 cilindros", "Rotativo", "Eléctrico"]
- traccion: Select ["Delantera", "Trasera", "4x4", "AWD"]
- capacidad_tanque: Float
- datos_tecnicos_extras: Table
  * clave: Data (ej: "Relación de compresión", "Presión de aceite")
  * valor: Data (ej: "10.5:1", "3.5 bar")

# === VTV Y MANTENIMIENTO PROGRAMADO ===
- vtv_vencimiento: Date
- vtv_ultima_inspeccion: Date
- vtv_proxima_inspeccion: Date ← Calculado: vtv_ultima_inspeccion + 1 año
- vtv_estacion: Data (nombre de la estación de inspección)

# === HISTORIAL DE PROPIEDAD MEJORADO ===
- historial_propietarios: Table
  * customer: Link → Customer (obligatorio)
  * contacto: Link → Contact (obligatorio)
  * fecha_desde: Date (obligatorio)
  * fecha_hasta: Date (null para propietario actual)
  * kilometraje_transferencia: Float (obligatorio)
  * motivo_cambio: Select ["Compra", "Transferencia", "Sucesión", "Donación", "Otros"]
  * validado_administrativo: Check (default 0)
  * documento_respaldo: Attach (escaneo de título, contrato, etc.)
  * observaciones: Small Text

# === FOTOS Y DOCUMENTACIÓN ===
- foto_principal: Attach Image
- fotos_adicionales: Table
  * tipo_foto: Select ["Frontal", "Lateral", "Trasera", "Motor", "Interior", "Documentación"]
  * foto: Attach Image
  * descripcion: Data
- documentos_vehiculo: Table
  * tipo_documento: Select ["Título", "Cédula", "Seguro", "VTV", "Otros"]
  * archivo: Attach
  * fecha_emision: Date
  * fecha_vencimiento: Date
  * observaciones: Small Text

# === MÉTODOS Y VALIDACIONES ===
@frappe.whitelist()
def actualizar_kilometraje(nuevo_kilometraje, orden_taller=None):
    # Validar que nuevo_kilometraje > kilometraje_actual
    # Actualizar campo
    # Crear registro en historial_kilometraje

def validate(self):
    # REGLA: Flotas solo para empresas
    if self.tipo_uso == "Flota" and self.empresa_propietaria:
        if frappe.db.get_value("Customer", self.empresa_propietaria, "customer_type") != "Company":
            frappe.throw("Las flotas solo pueden pertenecer a clientes de tipo Empresa")
    
    # REGLA: Particulares sin empresa
    if self.tipo_uso == "Particular" and self.empresa_propietaria:
        frappe.throw("Vehículos particulares no pueden tener empresa propietaria")
    
    # REGLA: Vehículos web siempre en borrador inicial
    if self.origen_creacion == "Web" and self.estado_vehiculo != "Borrador":
        frappe.throw("Vehículos creados desde web deben estar en estado Borrador")
    
    # Actualizar histórico de propietarios si cambia el customer
    if self.has_value_changed('empresa_propietaria') or self.has_value_changed('contacto_propietario'):
        self.actualizar_historial_propietarios()
Doctypes de Soporte para Vehículos
# === MARCA VEHÍCULO (Personalizado) ===
- nombre_marca: Data (Unique)
- pais_origen: Data
- grupo_empresarial: Data (ej: "Volkswagen Group", "Stellantis")
- logo_marca: Attach Image
- descripcion: Text
- activo: Check (default 1)
- modelos: Table → Link a Modelo Vehículo

# === MODELO VEHÍCULO (Personalizado) ===  
- nombre_modelo: Data
- marca: Link → Marca Vehículo (obligatorio)
- años_produccion: Data (ej: "2015-2020")
- segmento: Select ["City Car", "Subcompacto", "Compacto", "Mediano", "Grande", "SUV", "Pickup"]
- tipo_carroceria: Select ["Sedán", "Hatchback", "Station Wagon", "Coupé", "Convertible"]
- generacion: Data (ej: "MK7", "Tipo B")
- activo: Check (default 1)
2. GESTIÓN DE CLIENTES - ESTRUCTURA COMPLETA
Modificaciones en Customer Doctype
# === CAMPOS CALCULADOS (Read-only) ===
- es_flota: Check ← Calculado automáticamente
- cantidad_vehiculos_activos: Int ← Calculado automáticamente
- proximo_servicio: Date ← Calculado del vehículo con menor kilometraje para próximo servicio

# === MÉTODO DE CÁLCULO es_flota ===
def validate(self):
    if self.customer_type == "Company":
        vehiculos_activos = frappe.db.count("Vehículo", {
            "empresa_propietaria": self.name,
            "estado_vehiculo": "Activo"
        })
        self.cantidad_vehiculos_activos = vehiculos_activos
        self.es_flota = 1 if vehiculos_activos >= 3 else 0
    else:
        self.es_flota = 0
        self.cantidad_vehiculos_activos = frappe.db.count("Vehículo", {
            "empresa_propietaria": self.name,
            "estado_vehiculo": "Activo"
        })

# === TABLA VEHÍCULOS ASOCIADOS (Para acceso rápido administrativo) ===
- vehiculos_asociados: Table
  * vehiculo: Link → Vehículo
  * contacto_responsable: Link → Contact
  * fecha_asignacion: Date
  * observaciones: Small Text
Políticas de Acceso Estrictas por Rol
# === ROL: MECÁNICO_TALLER ===
- NO acceso a: Customer, Contact, Address
- Lectura en: Vehículo (solo campos técnicos: patente, datos técnicos, fotos)
- Lectura/Escritura en: Orden Taller (sin secciones financieras)

# === ROL: RECEPCIONISTA_TALLER ===  
- Lectura en: Customer (solo: nombre, teléfono_principal)
- Lectura en: Contact (solo: nombre, telefono)
- Lectura en: Vehículo (todos excepto: historial_propietarios, documentos sensibles)
- Lectura/Escritura en: Orden Taller (todas las secciones)

# === ROL: ADMINISTRATIVO_TALLER ===
- Acceso completo a todos los doctypes del sistema taller
- Validación de vehículos web
- Gestión de facturación y pagos

# === ROL: CLIENTE_WEB ===
- Solo acceso vía portal web a sus vehículos y órdenes
- Creación de vehículos en estado "Borrador"
- Solicitud de turnos y cotizaciones
3. CATÁLOGO DE ITEMS - SISTEMA DE COMPATIBILIDAD MEJORADO
Modificaciones en Item Doctype
# === PARA REPUESTOS (Stock Items) ===
- codigo_oe: Data (Código del fabricante original)
- codigos_alternativos: Table
  * tipo_codigo: Select ["OE Alternativo", "Competencia", "Genérico"]
  * codigo: Data
  * proveedor: Link → Supplier
- tiempo_instalacion_estimado: Float (horas, para cálculos de mano de obra)
- nivel_dificultad: Select ["Bajo", "Medio", "Alto", "Especializado"]
- herramienta_especial_requerida: Check
- herramientas_requeridas: Table
  * herramienta: Data
  * descripcion: Small Text

# === SISTEMA DE COMPATIBILIDAD POR ATRIBUTOS (NO TABLA) ===
- vehiculo_compatible_marca: Link → Marca Vehículo
- vehiculo_compatible_modelo: Link → Modelo Vehículo (dependiente de marca)
- vehiculo_compatible_año_desde: Int
- vehiculo_compatible_año_hasta: Int  
- vehiculo_compatible_motor: Data (ej: "1.6 16V", "2.0 TDI")
- vehiculo_compatible_transmision: Select ["Manual", "Automática", "CVT", "Todas"]
- vehiculo_compatible_posicion: Select ["Delantero", "Trasero", "Izquierdo", "Derecho", "General"]
- vehiculo_compatible_traccion: Select ["Delantera", "Trasera", "4x4", "Todas"]

# === PARA SERVICIOS (Non-Stock Items) ===
- tipo_servicio_taller: Link → Doctype personalizado "Tipo Servicio Taller"
- categoria_servicio: Select ["Mecánica", "Gomería", "Electricidad", "Chapa y Pintura", "Preventivo"]
- tiempo_estimado_ejecucion: Float (horas estándar)
- requiere_especializacion: Check
- especializacion_requerida: Link → Doctype personalizado "Especialización Técnico"
- repuestos_habituales: Table
  * repuesto: Link → Item
  * cantidad_estimada: Float
  * obligatorio: Check

# === ESTADO ITEMS NUEVOS ===
- es_borrador: Check (default 0)
- fecha_creacion_rapida: Date (si se creó desde orden taller)
- usuario_creador_rapido: Link → User
Flujo para Items que no Existen Inicialmente
# === BOTÓN "CREAR ITEM RÁPIDO" EN ORDEN TALLER ===
@frappe.whitelist()
def crear_item_rapido(codigo_oe, descripcion, marca_id=None, modelo_id=None):
    # Validar que no exista item con mismo código OE
    # Generar item_code automático si no hay OE
    item_code = codigo_oe if codigo_oe else f"GEN-{frappe.generate_hash(length=8)}"
    
    nuevo_item = frappe.new_doc("Item")
    nuevo_item.item_code = item_code
    nuevo_item.item_name = descripcion
    nuevo_item.item_group = "Repuestos por Clasificar"
    nuevo_item.is_stock_item = 1
    nuevo_item.es_borrador = 1
    nuevo_item.fecha_creacion_rapida = nowdate()
    nuevo_item.usuario_creador_rapido = frappe.session.user
    
    if marca_id:
        nuevo_item.vehiculo_compatible_marca = marca_id
    if modelo_id:
        nuevo_item.vehiculo_compatible_modelo = modelo_id
        
    nuevo_item.insert()
    
    # Crear tarea administrativa para completar item
    crear_tarea_completar_item(nuevo_item.name)
    
    return nuevo_item.name

# === TAREAS ADMINISTRATIVAS PARA ITEMS BORRADOR ===
- Doctype: "Tarea Completar Item"
- item: Link → Item
- prioridad: Select ["Baja", "Media", "Alta"]
- fecha_creacion: Date
- completado: Check
- observaciones: Text
5. ORDEN DE TALLER - ESTRUCTURA COMPLETA Y OPTIMIZADA
Doctype: Orden Taller (Personalizado)
# === INFORMACIÓN BÁSICA ===
- nombre: Autonumber (OT-YYYY-00001)
- patente_vehiculo: Link → Vehículo (obligatorio)
- fecha_ingreso: DateTime (default now)
- fecha_estimada_salida: Date
- prioridad: Select ["Normal", "Urgente", "Emergencia", "Programado"]
- estado: Select ["Presupuestando", "Confirmada", "En Proceso", "Espera Repuestos", "Completada", "Entregada", "Facturada"]

# === INFORMACIÓN VEHÍCULO (SOLO TÉCNICA) ===
- seccion_vehiculo: Section
- datos_vehiculo: HTML (campos de solo lectura desde Vehículo)
- kilometraje_ingreso: Float (obligatorio)
- combustible_ingreso: Select ["Reserva", "1/4", "1/2", "3/4", "Lleno"]
- observaciones_ingreso: Text (cliente describe el problema)

# === DIAGNÓSTICO CLIENTE ===
- seccion_diagnostico_cliente: Section
- diagnostico_cliente: Text (ampliación de observaciones_ingreso)
- sintomas_observados: Table
  * sintoma: Data (ej: "Ruido al frenar", "Vibración en volante")
  * frecuencia: Select ["Siempre", "Ocasional", "En frío", "En caliente"]
  * condiciones: Text (ej: "A partir de 60 km/h", "Al girar a la izquierda")

# === DIAGNÓSTICO TÉCNICO (MÚLTIPLES) ===
- diagnosticos_tecnicos: Table
  * tecnico: Link → Employee (auto-completar con usuario actual)
  * fecha_hora: DateTime (default now)
  * tipo_diagnostico: Select ["Visual", "Prueba en banco", "Prueba carretera", "Scanner"]
  * hallazgos: Text (descripción técnica detallada)
  * urgencia: Select ["Baja", "Media", "Alta", "Crítica"]
  * fotos_diagnostico: Table
    - foto: Attach Image
    - descripcion: Data
    - fecha_hora: DateTime (default now)

# === SERVICIOS RECOMENDADOS/ACEPTADOS ===
- servicios_recomendados: Table
  * servicio: Link → Item (tipo servicio)
  * recomendado_por: Link → Employee (usuario que recomendó)
  * motivo_recomendacion: Text (basado en diagnóstico)
  * prioridad: Select ["Puede hacerse", "Debe hacerse", "Urgente"]
  * aceptado_cliente: Check
  * fecha_aceptacion: DateTime
  * motivo_rechazo: Text (si no aceptado)

# === SERVICIOS CONFIRMADOS (TRABAJOS A REALIZAR) ===
- servicios_confirmados: Table
  * servicio: Link → Item (tipo servicio)
  * tecnico_asignado: Link → Employee (validar especialización si requiere)
  * estado_servicio: Select ["Pendiente", "En Proceso", "Completado", "Pausado"]
  * tiempo_estimado: Float (horas, desde item.tiempo_estimado_ejecucion)
  * tiempo_real: Float (horas, calculado de time_logs)
  * fecha_inicio: DateTime
  * fecha_fin: DateTime
  * observaciones_servicio: Text (durante ejecución)
  * fotos_servicio: Table
    - tipo_foto: Select ["Antes", "Durante", "Después"]
    - foto: Attach Image
    - descripcion: Data
    - fecha_hora: DateTime

# === REPUESTOS REQUERIDOS ===
- repuestos_requeridos: Table
  * repuesto: Link → Item (tipo repuesto)
  * cantidad_requerida: Float
  * origen_repuesto: Select ["Taller Provee", "Cliente Trae", "Comprar Proveedor"]
  * proveedor_sugerido: Link → Supplier (auto desde item.proveedores_habituales)
  * precio_unitario_estimado: Currency
  * estado_repuesto: Select ["Pendiente", "Pedido", "Recibido", "Disponible", "En uso"]
  * codigo_seguimiento: Data (generado al recibir repuestos del cliente)

# === FOTOS GENERALES ===
- fotos_recepcion: Table (estado general al ingreso)
  * foto: Attach Image
  * area_vehiculo: Select ["Frontal", "Lateral", "Trasera", "Interior", "Motor"]
  * descripcion: Data

# === INFORMACIÓN FINAL Y CIERRE ===
- observaciones_finales: Text (resumen técnico al finalizar)
- recomendaciones_futuras: Text (para próximo servicio)
- requiere_factura: Check (solo visible recepcionista/administrativo)
- factura_asociada: Link → Sales Invoice
- estado_pago: Select ["Pendiente", "Parcial", "Pagado", "Facturado"] ← Mecánicos solo ven Pendiente/Pagado
- monto_total: Currency (calculado, NO visible para mecánicos)
- saldo_pendiente: Currency (calculado, NO visible para mecánicos)

# === MÉTODOS PRINCIPALES ===
def calcular_monto_total(self):
    # Sumar servicios confirmados + repuestos requeridos
    pass

def actualizar_estado(self):
    # Lógica de transición de estados basada en progreso
    pass

def crear_tarea_completar_items_borrador(self):
    # Para items creados rápidamente en esta OT
    pass
6. FLUJOS DE ENTRADA MÚLTIPLES - IMPLEMENTACIÓN COMPLETA
Integración con frappe_appointment (Turnos)
# === EVENT HANDLER EN APPOINTMENT ===
def after_insert(doc, method):
    if doc.appointment_type == "Servicio Taller":
        # Crear Orden Taller en estado "Programada"
        ot = frappe.new_doc("Orden Taller")
        ot.patente_vehiculo = obtener_vehiculo_desde_appointment(doc)
        ot.estado = "Programada"
        ot.fecha_ingreso = doc.scheduled_time
        # Pre-cargar servicios según appointment_type
        ot.insert()

# === VALIDACIÓN DE COMPATIBILIDAD ===
@frappe.whitelist()
def validar_compatibilidad_turno(vehiculo_id, servicio_id):
    vehiculo = frappe.get_doc("Vehículo", vehiculo_id)
    servicio = frappe.get_doc("Item", servicio_id)
    
    # Validar compatibilidad servicio-vehículo
    return es_compatible(vehiculo, servicio)
Integración con Webshop (Cotizaciones Online)
# === DOCTYPE: COTIZACIÓN WEB ===
- cliente: Link → Customer (opcional, puede ser guest)
- vehiculo: Link → Vehículo (obligatorio para servicios)
- servicios_solicitados: Table
- repuestos_solicitados: Table  
- estado: Select ["Pendiente", "Enviada", "Aceptada", "Rechazada"]
- fecha_validez: Date
- total_cotizacion: Currency

# === CONVERSIÓN A ORDEN TALLER ===
@frappe.whitelist()
def convertir_cotizacion_web(cotizacion_id):
    cotizacion = frappe.get_doc("Cotización Web", cotizacion_id)
    ot = frappe.new_doc("Orden Taller")
    
    # Copiar datos de cotización
    ot.patente_vehiculo = cotizacion.vehiculo
    ot.servicios_recomendados = cotizacion.servicios_solicitados
    ot.estado = "Presupuestando"
    
    # Relación bidireccional
    ot.cotizacion_web = cotizacion_id
    cotizacion.orden_taller_asociada = ot.name
    
    ot.insert()
    cotizacion.save()
Flujo Taller Directo
# === VEHÍCULO EXISTENTE ===
- Recepcionista selecciona vehículo existente
- Carga diagnóstico cliente básico
- Técnico completa diagnóstico técnico posteriormente

# === VEHÍCULO NUEVO (sin cliente identificado) ===
- Crear vehículo con estado "Borrador"
- Campos mínimos: patente, marca, modelo, año
- empresa_propietaria y contacto_propietario vacíos
- Administrativo luego asigna propietario y valida
Integración POS
# === PARA VENTA RÁPIDA ===
- Repuestos sin instalación: venta directa
- Servicios o repuestos con instalación: 
  * Crear Orden Taller ligera
  * Vehículo obligatorio para servicios
  * Flujo simplificado de diagnóstico
7. GESTIÓN DE REPUESTOS - FLUJO COMPLETO
Confirmación y Recepción de Repuestos
# === PROCESO CLIENTE_TRAE MEJORADO ===
1. Orden taller: origen_repuesto = "Cliente Trae"
2. Recepcionista marca como "Pendiente"
3. Cuando cliente trae repuesto:
   - Recepcionista verifica y marca como "Recibido"
   - Sistema genera código_seguimiento único (ej: CT-OT00001-001)
   - Repuesto va a almacén "Repuestos Cliente"
   - Notificación automática al técnico asignado

4. Al usar repuesto:
   - Técnico escanea código_seguimiento → marca como "En uso"
   - Stock Entry de consumo (sin valor contable)

# === PROCESO COMPRAR_PROVEEDOR ===
1. origen_repuesto = "Comprar Proveedor"
2. Automáticamente crear Material Request
3. Convertir a Purchase Order con proveedor_sugerido
4. Seguimiento de recepción con Purchase Receipt
5. Al recibir: estado_repuesto = "Disponible"
Sistema de Códigos de Seguimiento
# === GENERACIÓN AUTOMÁTICA ===
def generar_codigo_seguimiento(orden_taller, consecutivo):
    return f"CT-{orden_taller}-{str(consecutivo).zfill(3)}"

# === VALIDACIÓN POR CÓDIGO QR ===
@frappe.whitelist()
def validar_codigo_seguimiento(codigo, orden_taller):
    # Buscar repuesto con ese código en la OT
    # Validar que esté en estado "Recibido"
    # Permitir cambio a "En uso"
8. FACTURACIÓN Y PAGOS - INTEGRACIÓN SEGURA
Eliminación de Campos Financieros Visibles para Mecánicos
# === EN ORDEN TALLER ===
- requiere_factura: Check ← Solo visible para recepcionista/administrativo
- factura_asociada: Link → Sales Invoice ← Auto-completado
- estado_pago: Select ["Pendiente", "Pagado"] ← Mecánicos solo ven estos dos estados

# === MONTOS OCULTOS PARA MECÁNICOS ===
# Los campos monto_total y saldo_pendiente tienen permisos restringidos
# Solo roles recepcionista/administrativo pueden verlos

# === INTEGRACIÓN CON MÓDULO DE PAGOS ===
@frappe.whitelist()
def registrar_pago_directo(orden_taller, monto, metodo_pago):
    # Crear Payment Entry directo
    # Sin generar Sales Invoice si no es necesario
    # Actualizar estado_pago a "Pagado"
Flujo de Facturación Flexible
# === CUANDO require_factura = True ===
1. Botón "Generar Factura" disponible para administrativo
2. Crear Sales Invoice desde servicios_confirmados + repuestos_requeridos
3. Vincular automáticamente a orden taller
4. estado_pago = "Facturado"

# === CUANDO require_factura = False ===
1. Registrar pago directo con Payment Entry
2. estado_pago = "Pagado"
3. No se genera Sales Invoice
9. MANTENIMIENTOS PROGRAMADOS - SISTEMA COMPLETO
Doctype: Programa Mantenimiento Vehículo
- vehiculo: Link → Vehículo (obligatorio)
- servicio: Link → Item (servicio, obligatorio)
- intervalo_km: Int (obligatorio)
- intervalo_meses: Int (obligatorio)
- ultimo_realizado: Date
- ultimo_kilometraje: Float
- proximo_km: Float ← Calculado: ultimo_kilometraje + intervalo_km
- proximo_mes: Date ← Calculado: ultimo_realizado + intervalo_meses
- prioridad: Select ["Baja", "Media", "Alta", "Urgente"] ← Calculado por proximidad

# === AL CREAR ORDEN TALLER ===
def sugerir_mantenimientos_programados(vehiculo_id, kilometraje_actual):
    programas = frappe.get_all("Programa Mantenimiento Vehículo", 
        filters={"vehiculo": vehiculo_id})
    
    sugerencias = []
    for programa in programas:
        if (kilometraje_actual >= programa.proximo_km or 
            date_diff(today(), programa.proximo_mes) >= 0):
            sugerencias.append(programa)
    
    return sugerencias
10. CAMBIOS DE PROPIETARIO - FLUJO WEB + ADMIN
Integración Creación Web de Vehículos
# === FORMULARIO WEB PÚBLICO ===
- Campos: patente, marca, modelo, año, color, kilometraje
- Validación básica de formato
- Si patente existe: sugerir vincularse como nuevo propietario
- Si patente nueva: crear vehículo como "Borrador"

# === PROCESO ADMINISTRATIVO DE VALIDACIÓN ===
1. Notificación: "Nuevo vehículo web por validar"
2. Administrativo verifica datos en sistemas externos (DNRPA, etc.)
3. Si es transferencia: 
   - Buscar propietario anterior en historial
   - Contactar para confirmación
   - Actualizar historial_propietarios con nuevo registro

4. Activar vehículo: estado_vehiculo = "Activo"
5. Notificar al cliente: "Vehículo validado correctamente"
Historial de Propietarios Automático
def actualizar_historial_propietarios(self):
    if self.has_value_changed('empresa_propietaria'):
        # Cerrar registro anterior si existe
        if self.empresa_propietaria_anterior:
            frappe.db.set_value("Historial Propietarios", 
                {"vehiculo": self.name, "fecha_hasta": None},
                "fecha_hasta", today()
            )
        
        # Crear nuevo registro
        nuevo_registro = frappe.new_doc("Historial Propietarios")
        nuevo_registro.vehiculo = self.name
        nuevo_registro.customer = self.empresa_propietaria
        nuevo_registro.contacto = self.contacto_propietario
        nuevo_registro.fecha_desde = today()
        nuevo_registro.kilometraje_transferencia = self.kilometraje_actual
        nuevo_registro.insert()