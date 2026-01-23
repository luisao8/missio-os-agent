const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, ImageRun,
        Header, Footer, AlignmentType, HeadingLevel, BorderStyle, WidthType,
        ShadingType, VerticalAlign, PageNumber, LevelFormat } = require('docx');
const fs = require('fs');
const path = require('path');

const logoPath = '/Users/luisalarcon/Documents/Pruebas/Claude Code/general-assistant/.claude/skills/docx/logo-missio.png';
const outputPath = '/Users/luisalarcon/Documents/Pruebas/Claude Code/general-assistant/clientes/Carles Cross/Rocabert_Herramientas_Tecnologicas.docx';

const tableBorder = { style: BorderStyle.SINGLE, size: 1, color: "CCCCCC" };
const cellBorders = { top: tableBorder, bottom: tableBorder, left: tableBorder, right: tableBorder };

// Helper functions
const h1 = (text) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(text)] });
const h2 = (text) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun(text)] });
const h3 = (text) => new Paragraph({ heading: HeadingLevel.HEADING_3, children: [new TextRun(text)] });
const p = (text) => new Paragraph({ spacing: { after: 120 }, children: [new TextRun({ text, size: 22 })] });
const bold = (text) => new Paragraph({ spacing: { after: 120 }, children: [new TextRun({ text, bold: true, size: 22 })] });
const space = () => new Paragraph({ children: [] });

// Table helper
const createTable = (headers, rows) => {
  const colWidth = Math.floor(9360 / headers.length);
  return new Table({
    columnWidths: headers.map(() => colWidth),
    rows: [
      new TableRow({
        tableHeader: true,
        children: headers.map(h => new TableCell({
          borders: cellBorders,
          width: { size: colWidth, type: WidthType.DXA },
          shading: { fill: "1a1a2e", type: ShadingType.CLEAR },
          verticalAlign: VerticalAlign.CENTER,
          children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: h, bold: true, size: 20, color: "FFFFFF" })] })]
        }))
      }),
      ...rows.map(row => new TableRow({
        children: row.map(cell => new TableCell({
          borders: cellBorders,
          width: { size: colWidth, type: WidthType.DXA },
          children: [new Paragraph({ children: [new TextRun({ text: cell, size: 20 })] })]
        }))
      }))
    ]
  });
};

const doc = new Document({
  styles: {
    default: { document: { run: { font: "Verdana", size: 22 } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal",
        run: { size: 48, bold: true, color: "000000", font: "Verdana" },
        paragraph: { spacing: { before: 240, after: 120 }, alignment: AlignmentType.CENTER } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 32, bold: true, color: "1a1a2e", font: "Verdana" },
        paragraph: { spacing: { before: 360, after: 240 }, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 26, bold: true, color: "333333", font: "Verdana" },
        paragraph: { spacing: { before: 240, after: 180 }, outlineLevel: 1 } },
      { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 24, bold: true, color: "555555", font: "Verdana" },
        paragraph: { spacing: { before: 180, after: 120 }, outlineLevel: 2 } }
    ]
  },
  numbering: {
    config: [
      { reference: "bullet-list",
        levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] }
    ]
  },
  sections: [{
    properties: { page: { margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 } } },
    headers: {
      default: new Header({
        children: [new Paragraph({
          alignment: AlignmentType.RIGHT,
          children: [new ImageRun({
            type: "png",
            data: fs.readFileSync(logoPath),
            transformation: { width: 120, height: 29 },
            altText: { title: "Missio IA", description: "Logo Missio IA", name: "logo-missio" }
          })]
        })]
      })
    },
    footers: {
      default: new Footer({
        children: [new Paragraph({
          alignment: AlignmentType.CENTER,
          children: [
            new TextRun({ text: "Missio IA | luis@missioia.com | ", size: 18, color: "666666" }),
            new TextRun({ text: "Página ", size: 18, color: "666666" }),
            new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "666666" })
          ]
        })]
      })
    },
    children: [
      // Title
      new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun("Herramientas Tecnológicas para Despachos de Abogados")] }),
      new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 480 }, children: [new TextRun({ text: "Estudio de Mercado", size: 28, italics: true, color: "666666" })] }),
      new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 120 }, children: [new TextRun({ text: "Preparado por: Missio IA", size: 22 })] }),
      new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 480 }, children: [new TextRun({ text: "Diciembre 2024", size: 22 })] }),

      // Intro
      h1("Introducción"),
      p("El sector legal español está experimentando una transformación significativa. Han surgido herramientas de inteligencia artificial diseñadas específicamente para abogados que permiten:"),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Realizar due diligence en días en lugar de semanas", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Generar contratos en minutos en lugar de horas", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Buscar jurisprudencia en segundos en lugar de días", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, spacing: { after: 240 }, children: [new TextRun({ text: "Gestionar notificaciones de LexNET de forma automatizada", size: 22 })] }),
      p("Este documento presenta un análisis de las soluciones disponibles en el mercado, organizadas por área de práctica."),
      space(),

      // 1. M&A
      h1("1. M&A y Compraventa de Empresas"),
      h2("Soluciones disponibles"),
      createTable(
        ["Herramienta", "Función", "Modelo de precio"],
        [
          ["Bigle Legal CLM", "Automatización de contratos con IA integrada (Libra)", "Personalizado"],
          ["Luminance", "Due diligence con IA - detección de riesgos y anomalías", "Enterprise"],
          ["Kira Systems", "Extracción de cláusulas y análisis de contratos M&A", "Enterprise"],
          ["Diligen", "Resúmenes automáticos y señalización de riesgos", "Mid-market"]
        ]
      ),
      space(),
      h3("Casos de uso típicos"),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Automatización de NDAs pre-deal, LOIs y SPAs estándar", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Revisión masiva de documentos en operaciones de compraventa", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Detección de cláusulas problemáticas o inusuales", size: 22 })] }),
      space(),

      // 2. Procesal Civil
      h1("2. Procesal Civil"),
      h2("Soluciones disponibles"),
      createTable(
        ["Herramienta", "Función", "Modelo de precio"],
        [
          ["Little John", "Gestión automatizada de notificaciones LexNET", "Sin coste de licencia"],
          ["Vincent AI (vLex)", "Análisis de demandas, detección de puntos débiles", "Suscripción"],
          ["Argus Legal AI", "Automatización de respuestas a demandas", "Suscripción"],
          ["GenIA-L Juris (Lefebvre)", "Análisis jurisprudencial predictivo", "Suscripción"],
          ["Iberley IA", "Redacción de escritos y recursos", "Suscripción"]
        ]
      ),
      space(),
      h3("Casos de uso típicos"),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Extracción automática de información clave de notificaciones judiciales", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Búsqueda de jurisprudencia relevante para un caso", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Generación de borradores de escritos procesales", size: 22 })] }),
      space(),

      // 3. Procesal Laboral
      h1("3. Procesal Laboral"),
      h2("Soluciones disponibles"),
      createTable(
        ["Herramienta", "Función", "Modelo de precio"],
        [
          ["MIAbogado (Ecix)", "Consultas laborales y generación de documentos", "~50€/usuario/mes"],
          ["Argus Legal AI", "Respuestas automatizadas a demandas laborales", "Suscripción"],
          ["Aranzadi Jurimetría", "Predicción de resultados en litigios", "Suscripción"],
          ["Tirant PRIME Conversa", "Especializado en derecho laboral español", "Suscripción"]
        ]
      ),
      space(),
      h3("Casos de uso típicos"),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Consultas rápidas de normativa laboral vigente", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Generación de cartas de despido y finiquitos", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Análisis predictivo de probabilidad de éxito en juicio", size: 22 })] }),
      space(),

      // 4. Mercantil
      h1("4. Mercantil y Societario"),
      h2("Soluciones disponibles"),
      createTable(
        ["Herramienta", "Función", "Modelo de precio"],
        [
          ["Bigle Legal", "Automatización de actas, estatutos, pactos de socios", "Personalizado"],
          ["Vincent AI", "Transcripción de juntas grabadas → actas automáticas", "Suscripción"],
          ["MIAbogado", "Consultas mercantiles y revisión de estatutos", "~50€/usuario/mes"],
          ["Docusign CLM", "Gestión del ciclo de vida de contratos mercantiles", "Suscripción"]
        ]
      ),
      space(),
      h3("Casos de uso típicos"),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Transcripción automática de juntas de accionistas", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Generación de actas y documentos societarios", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Gestión de pactos de socios con cláusulas parametrizables", size: 22 })] }),
      space(),

      // 5. Inmobiliario
      h1("5. Inmobiliario"),
      h2("Soluciones disponibles"),
      createTable(
        ["Herramienta", "Función", "Modelo de precio"],
        [
          ["Bigle Legal", "Automatización de contratos de arras, compraventa, arrendamiento", "Personalizado"],
          ["MIAbogado", "Consultas urbanísticas y normativa de arrendamientos", "~50€/usuario/mes"],
          ["Rent Manager", "Gestión de propiedades y transacciones", "Suscripción"]
        ]
      ),
      space(),
      h3("Casos de uso típicos"),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Generación de contratos de arras y arrendamiento", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Consultas sobre normativa urbanística", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Gestión de carteras de propiedades", size: 22 })] }),
      space(),

      // 6. Fiscal
      h1("6. Fiscal"),
      h2("Soluciones disponibles"),
      createTable(
        ["Herramienta", "Función", "Modelo de precio"],
        [
          ["AsesorIA (TaxDown)", "Chat IA experto en fiscalidad española", "Gratuito"],
          ["Lefebvre Mementos + IA", "Base de datos fiscal con asistente IA", "Suscripción"],
          ["MIAbogado", "Área tributaria especializada", "~50€/usuario/mes"],
          ["CAIFIS", "Software de gestión fiscal y presentación de impuestos", "Por consultar"]
        ]
      ),
      space(),
      h3("Casos de uso típicos"),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Consultas sobre normativa fiscal vigente", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Preparación de recursos ante AEAT", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Planificación fiscal", size: 22 })] }),
      space(),

      // 7. Laboral
      h1("7. Laboral (Asesoría a empresas)"),
      h2("Soluciones disponibles"),
      createTable(
        ["Herramienta", "Función", "Modelo de precio"],
        [
          ["a3innuva Nómina", "Nóminas cloud para asesorías (+4M nóminas/mes)", "Suscripción"],
          ["Sage 200 Laboral", "Gestión laboral automatizada", "~765€/año"],
          ["NominaSol", "Homologado por Seguridad Social", "Por consultar"],
          ["Quipu", "Nóminas + contabilidad integrada", "80-125€/mes"]
        ]
      ),
      space(),
      h3("Casos de uso típicos"),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Gestión de nóminas de múltiples clientes", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Altas y bajas en Seguridad Social", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Aplicación de convenios colectivos", size: 22 })] }),
      space(),

      // 8. Contabilidad
      h1("8. Contabilidad"),
      h2("Soluciones disponibles"),
      createTable(
        ["Herramienta", "Función", "Modelo de precio"],
        [
          ["Sage 200", "Contabilidad con automatización IA", "Suscripción"],
          ["Holded", "Contabilidad cloud integrada con bancos", "Suscripción"],
          ["Quipu", "Automatización de ingresos/gastos habituales", "80-125€/mes"]
        ]
      ),
      space(),
      h3("Casos de uso típicos"),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Conciliación bancaria automática", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Generación de asientos contables", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Cierres mensuales y trimestrales", size: 22 })] }),
      space(),

      // 9. Transversales
      h1("9. Herramientas Transversales"),
      h2("Gestión de Clientes (CRM)"),
      createTable(
        ["Herramienta", "Función", "Modelo de precio"],
        [
          ["HubSpot CRM", "CRM completo para gestión de clientes", "Gratuito"],
          ["SuDespacho CRM", "CRM específico para abogados españoles (+96.000 despachos)", "Desde 35,95€/mes"]
        ]
      ),
      space(),
      h2("Captación de Clientes"),
      createTable(
        ["Herramienta", "Función", "Modelo de precio"],
        [
          ["Landbot / Aunoa", "Chatbots para filtrar consultas web 24/7", "Desde 30€/mes"],
          ["Smith.ai", "Recepcionista virtual IA", "Por consultar"]
        ]
      ),
      space(),
      h2("Productividad"),
      createTable(
        ["Herramienta", "Función"],
        [
          ["Vincent AI - Transcripción", "Reuniones grabadas → actas automáticas"],
          ["Notion / Coda", "Wiki interno, procedimientos, base de conocimiento"],
          ["Trello / Asana", "Gestión de tareas por caso"]
        ]
      ),
      space(),

      // 10. Fichas destacadas
      h1("10. Fichas de Herramientas Destacadas"),
      h2("MIAbogado (Ecix)"),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Web: ecix.tech/miabogado", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Precio: ~50€/usuario/mes", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Funciones: Consultas legales, revisión documental, generación de documentos, due diligence", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Precisión reportada: 97%", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Certificaciones: ISO27001, Esquema Nacional de Seguridad", size: 22 })] }),
      space(),
      h2("Bigle Legal"),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Web: biglelegal.com/es", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Productos: Bigle CLM, Bigle Sign, Bigle Libra (IA), Bigle Academy", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Función: Creación de documentos legales automatizada, firma electrónica", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Integraciones: Microsoft 365, Google Drive, DocuSign, HubSpot", size: 22 })] }),
      space(),
      h2("Vincent AI (vLex)"),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Web: vlex.es/vincent-ai", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Funciones: Análisis documental, transcripción, búsqueda jurisprudencial, argumentación", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Diferencial: Entrenado en base de datos legal real", size: 22 })] }),
      space(),
      h2("Little John"),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Web: littlejohn.ai", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Función: Gestión automatizada de notificaciones LexNET", size: 22 })] }),
      new Paragraph({ numbering: { reference: "bullet-list", level: 0 }, children: [new TextRun({ text: "Precio: Sin coste de licencia", size: 22 })] }),
      space(),

      // Anexo
      h1("Anexo: Directorio de Herramientas"),
      createTable(
        ["Herramienta", "Web", "Especialidad"],
        [
          ["Bigle Legal", "biglelegal.com/es", "Automatización contratos"],
          ["Vincent AI", "vlex.es/vincent-ai", "IA jurídica, transcripción"],
          ["Little John", "littlejohn.ai", "Gestión LexNET"],
          ["MIAbogado", "ecix.tech/miabogado", "Copiloto legal IA"],
          ["Luminance", "luminance.com", "Due diligence M&A"],
          ["Kira Systems", "kirasystems.com", "Análisis contratos M&A"],
          ["Argus Legal AI", "arguslegal.ai", "Automatización escritos"],
          ["HubSpot CRM", "hubspot.es", "CRM gratuito"],
          ["SuDespacho", "sudespacho.net", "CRM para abogados"],
          ["AsesorIA", "taxdown.es/asesor-ia", "Consultas fiscales"],
          ["Sage 200", "sage.com/es", "Contabilidad y nóminas"],
          ["Holded", "holded.com", "Contabilidad cloud"],
          ["Quipu", "getquipu.com", "Contabilidad y nóminas"],
          ["Iberley IA", "iberley.es/iberley-ia", "Redacción escritos"],
          ["GenIA-L Juris", "lefebvre.es", "Análisis jurisprudencial"],
          ["Tirant PRIME", "prime.tirant.com", "Derecho laboral"],
          ["Aranzadi", "aranzadilaley.es", "Jurimetría"]
        ]
      )
    ]
  }]
});

Packer.toBuffer(doc).then(buffer => {
  fs.writeFileSync(outputPath, buffer);
  console.log('Documento creado: ' + outputPath);
});
