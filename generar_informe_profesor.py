import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def generar_pdf_profesor():
    desktop_path = os.path.expanduser("~/Desktop")
    pdf_filename = os.path.join(desktop_path, "Informe_Proyecto_OftApp.pdf")

    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=letter,
        rightMargin=40, leftMargin=40,
        topMargin=40, bottomMargin=40
    )

    styles = getSampleStyleSheet()

    titulo_style = ParagraphStyle(
        'TituloProfesor',
        parent=styles['Heading1'],
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#004D40'),
        spaceAfter=8
    )

    subtitulo_style = ParagraphStyle(
        'SubTituloProfesor',
        parent=styles['Normal'],
        fontSize=11,
        leading=15,
        textColor=colors.HexColor('#0F766E'),
        spaceAfter=15
    )

    h2_style = ParagraphStyle(
        'H2Profesor',
        parent=styles['Heading2'],
        fontSize=13,
        leading=16,
        textColor=colors.HexColor('#0B5A4E'),
        spaceBefore=12,
        spaceAfter=6
    )

    body_style = ParagraphStyle(
        'BodyProfesor',
        parent=styles['Normal'],
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor('#2D3748'),
        spaceAfter=6
    )

    story = []

    # Header
    story.append(Paragraph("Informe Técnico del Proyecto - OftApp", titulo_style))
    story.append(Paragraph("Respuesta a Observaciones de Arquitectura, Microservicios, Persistencia Offline y Testing", subtitulo_style))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#004D40'), spaceAfter=10))

    # 1. Integración con Microservicio Propio
    story.append(Paragraph("1. Conexión App Móvil y Microservicio Spring Boot Propiamente", h2_style))
    story.append(Paragraph(
        "Para dar cumplimiento a la solicitud de conectar la aplicación móvil con un microservicio propio, se ha implementado el cliente HTTP "
        "<b>OftAppBackendApi</b> mediante <b>Retrofit 2</b>. La aplicación se conecta al servidor backend Spring Boot en <code>http://10.0.2.2:8080/api/v1/examenes</code> "
        "(para emuladores Android). Esto permite realizar operaciones de guardado (<code>POST</code>) y recuperación (<code>GET</code>) de exámenes clínicos "
        "directamente en la base de datos central del microservicio.",
        body_style
    ))

    # 2. Persistencia Offline y Sincronización
    story.append(Paragraph("2. Persistencia Offline y Sincronización Automática", h2_style))
    story.append(Paragraph(
        "El sistema implementa una arquitectura <b>Offline-First</b> utilizando base de datos local SQLite (con cifrado y gestión centralizada en <code>OftDatabase.kt</code>). "
        "Cuando el dispositivo se encuentra sin conexión a internet, los registros médicos creados por el tecnólogo se almacenan localmente marcados con un indicador de pendiente "
        "(<code>sincronizado = 0</code>). Mediante el componente <b>NetworkMonitor</b> (basado en <code>ConnectivityManager</code>), la aplicación detecta el retorno "
        "de la conectividad a internet en tiempo real y dispara automáticamente la sincronización de los registros pendientes hacia el servidor Spring Boot.",
        body_style
    ))

    # 3. Pruebas Unitarias y de Cobertura
    story.append(Paragraph("3. Pruebas Unitarias y Cobertura de Lógica Real", h2_style))
    story.append(Paragraph(
        "Se ha integrado un conjunto robusto de pruebas unitarias y parametrizadas utilizando la plataforma moderna **JUnit 5** (con `junit-jupiter` y `junit-platform-launcher`), "
        "cubriendo la lógica de negocio en ViewModels, autenticación y flujos offline. Las pruebas ejecutan con éxito el 100% de los escenarios acreditados.",
        body_style
    ))

    # 4. Tabla resumida de componentes
    story.append(Paragraph("4. Resumen de Componentes Clave", h2_style))

    data_resumen = [
        ["Módulo / Componente", "Tecnología", "Propósito Académico y Técnico"],
        ["Microservicio Backend", "Spring Boot 3.2, JPA, H2", "Servidor REST centralizado y documentación interactiva Swagger UI."],
        ["Cliente API Android", "Retrofit 2 & Gson", "Comunicación HTTP bidireccional entre la app y el microservicio."],
        ["Persistencia Offline", "SQLite / OftDatabase", "Almacenamiento local resiliente ante cortes de conectividad."],
        ["Sincronización Red", "NetworkMonitor", "Detección de conectividad en tiempo real y reintento automático."],
        ["Suite de Testing", "JUnit 5", "Acreditación de pruebas unitarias sobre lógica real del sistema."]
    ]

    t = Table(data_resumen, colWidths=[110, 140, 250])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0F766E')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 9),
        ('BOTTOMPADDING', (0,0), (-1,0), 5),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor('#F8FAFC')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,1), (-1,-1), 8),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t)

    doc.build(story)
    print(f"PDF generado para el profesor en: {pdf_filename}")

if __name__ == "__main__":
    generar_pdf_profesor()
