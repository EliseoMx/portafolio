"""Genera public/index.html (inglés, el principal) y public/es/index.html (español).

Para cambiar un texto, edítalo aquí en los dos idiomas y ejecuta: python3 build.py
"""
import hashlib
import json
import re
from datetime import date
from html import escape as e
from pathlib import Path

SITE = "https://madridmoreno.com"
GITHUB = "https://github.com/EliseoMx"
EMAIL = "mxme980127@outlook.es"
LINKEDIN = "https://www.linkedin.com/in/mxme980127/"

# Número de cédula profesional. Vacío = no se muestra. La SEP no da una liga por persona: se busca por número.
CEDULA = "13890212"
SEP = "https://cedulaprofesional.sep.gob.mx/"
# Constancia de la SEP: dura 30 días; al vencer deja de mostrarse en la siguiente publicación.
# Con una nueva: cambia folio y fecha, y genera otra vez public/assets/qr-constancia.svg.
# La liga del QR original incluye la CURP: aquí va solo el folio.
FOLIO, FOLIO_VENCE = "7760615", date(2027, 1, 22)
FOLIO_URL = f"{SEP}cedula-profesional/validar-folio?id={FOLIO}"

# Cada texto es (español, inglés)
T = {
    "title": ("Eliseo Madrid, Sr. Data Engineer", "Eliseo Madrid, Sr. Data Engineer"),
    "desc": ("Data Engineer en Jalisco, México. Pipelines de datos con Azure, Databricks, PySpark, dbt y Airflow.",
             "Data Engineer in Jalisco, Mexico. Data pipelines with Azure, Databricks, PySpark, dbt and Airflow."),
    "n_tools": ("Aptitudes", "Skills"), "n_proj": ("Proyectos", "Projects"),
    "n_exp": ("Experiencia", "Experience"), "n_cert": ("Certificaciones", "Certifications"),
    "nav": ("Secciones", "Sections"),
    "dark": ("Modo oscuro", "Dark mode"), "light": ("Modo claro", "Light mode"),
    "lead": ("Soy Sr. Data Engineer en Jalisco, México, con 7 años de experiencia. Construyo los pipelines que llevan los datos desde su origen hasta el reporte.",
             "I'm a Sr. Data Engineer in Jalisco, Mexico, with 7 years of experience. I build the pipelines that take data from its source to the report."),
    "cv": ("Descargar CV (en inglés)", "Download CV"),
    "cover": ("Flujo de datos: SQL y APIs, Data Factory, Databricks, Delta Lake y Power BI", "Data flow: SQL and APIs, Data Factory, Databricks, Delta Lake and Power BI"),
    "photo": ("Retrato de Eliseo Madrid", "Portrait of Eliseo Madrid"),
    "headline": ("Sr. Data Engineer | Azure, Databricks, PySpark, dbt y Airflow", "Sr. Data Engineer | Azure, Databricks, PySpark, dbt and Airflow"),
    "place": ("Jalisco, México", "Jalisco, Mexico"),
    "h_about": ("Acerca de", "About"),
    "about": ("Me enfoco en automatizar procesos, cuidar la calidad de los datos y aprovechar mejor los recursos de TI. También he liderado equipos.",
              "I focus on automating processes, ensuring data quality and making better use of IT resources. I've also led teams."),
    "h_edu": ("Educación", "Education"),
    "degree": ("Ingeniería Robótica", "B.S. in Robotics Engineering"),
    "ced": ("Cédula profesional", "Professional license (Mexico)"), "ced_v": ("Buscar en la SEP", "Look it up at SEP"),
    "con": ("Constancia de Situación Profesional", "Professional Status Certificate"),
    "con_by": ("Secretaría de Educación Pública (SEP)", "Mexican Ministry of Public Education (SEP)"),
    "con_when": ("Dic 2026, folio 007760615", "Dec 2026, folio 007760615"),
    "con_v": ("Validar en la SEP", "Validate with SEP"), "con_qr": ("Código QR para validar la constancia en la SEP", "QR code to validate the certificate with SEP"),
    "copy": ("Copiar número", "Copy number"), "copied": ("Copiado", "Copied"),
    "docker": ("Todo corre en Docker", "Everything runs in Docker"), "see": ("Ver diploma", "View certificate"),
    "h_lang": ("Idiomas", "Languages"),
    "es": ("Español", "Spanish"), "es_l": ("Nativo", "Native"),
    "en": ("Inglés", "English"), "en_l": ("B2, intermedio alto (EF SET 59/100)", "B2, upper intermediate (EF SET 59/100)"),
    "mail": ("Correo", "Email"),
    "h_tools": ("Aptitudes", "Skills"),
    "s_tools": ("Mis herramientas principales, según el lugar que ocupan en un flujo de datos.",
                "My main tools, placed where they sit in a data flow."),
    "st1": ("Origen", "Source"), "st2": ("Ingesta", "Ingestion"), "st3": ("Transformación", "Transformation"), "st4": ("Entrega", "Delivery"),
    "rest": ("autenticación y paginación", "authentication and pagination"),
    "sqls": ("administración y procedimientos", "administration and procedures"),
    "oracle": ("integraciones entre sistemas", "cross-system integrations"),
    "adf": ("cargas incrementales y CDC", "incremental loads and CDC"),
    "dbt": ("modelos incrementales y pruebas", "incremental models and tests"),
    "pbi": ("reportes y tableros", "reports and dashboards"),
    "mart": ("listos para analizar", "ready for analysis"),
    "orch": ("Orquestación y despliegue", "Orchestration and deployment"),
    "h_proj": ("Proyectos", "Projects"),
    "s_proj": ("Una selección de lo que he construido. El código está en GitHub.",
               "A selection of what I've built. The code is on GitHub."),
    "tm": ("Recibe las coordenadas de un territorio y genera la imagen del área: el mapa de la zona, el polígono y un pin en cada vértice. Funciona como programa de Windows o como API, y no necesita clave ni cuenta.",
           "Takes a territory's coordinates and produces an image of the area: the local map, the polygon and a pin on every vertex. It runs as a Windows program or as an API, with no key or account needed."),
    "tm_alt": ("Mapa de una zona de Zapopan con un territorio delimitado en rojo y un pin en cada esquina",
               "Map of part of Zapopan with a territory outlined in red and a pin on each corner"),
    "code": ("Código", "Code"), "code_api": ("Código de la API", "API code"), "live": ("Ver en línea", "See it live"),
    "tk_alt": ("Pantalla de bienvenida del sistema de tickets con los pasos de un caso", "Welcome screen of the ticketing system showing the steps of a case"),
    "cc_alt": ("La API entrega el reporte en JSON, XML o PDF", "The API delivers the report as JSON, XML or PDF"),
    "db_alt": ("Linaje de dbt: de las tablas raw a staging y a los modelos dim_clientes y fct_pedidos", "dbt lineage: from raw tables to staging and the dim_clientes and fct_pedidos models"),
    "tk_n": ("Sistema de tickets", "Ticketing system"),
    "tk": ("Soporte técnico para varias empresas, con roles, avisos por correo y un PDF con el historial al cerrar cada caso. Corre en mi propio servidor.",
           "Technical support for multiple companies, with roles, email notifications and a PDF history when each case closes. It runs on my own server."),
    "cc_n": ("API Círculo de Crédito", "Círculo de Crédito API"),
    "cc": ("Cliente que consulta reportes de crédito y los entrega en JSON, XML o PDF, listo para integrarse con otros procesos.",
           "Client that retrieves credit reports and delivers them as JSON, XML or PDF, ready to plug into other processes."),
    "db_n": ("Tienda con dbt", "Store with dbt"),
    "db": ("Práctica de modelado con datos ficticios: capas staging y marts, modelo incremental, historial de cambios y pruebas de calidad.",
           "Modelling practice with fictional data: staging and marts layers, an incremental model, change history and quality tests."),
    "h_exp": ("Experiencia", "Experience"), "h_cert": ("Licencias y certificaciones", "Licenses and certifications"),
    "verify": ("Verificar credencial", "Verify credential"),
    "h_contact": ("Contacto", "Contact"),
}

# Íconos en public/assets/tools: (ícono, nombre)
MORE = [
    (("Lenguajes", "Languages"), [("python", "Python"), ("spark", "PySpark"), ("sql", "SQL"), ("shell", "Shell")]),
    (("Datos", "Data"), [("spark", "Apache Spark"), ("delta-lake", "Delta Lake"), ("medallion", "Medallion"), ("power-automate", "Power Automate"), ("duckdb", "DuckDB")]),
    (("Aplicaciones", "Applications"), [("django", "Django"), ("fastapi", "FastAPI"), ("docker", "Docker"), ("linux", "Linux")]),
]
ORCH = [("airflow", "Apache Airflow"), ("control-m", "Control-M"), ("github-actions", "GitHub Actions")]

# Diagrama de cada proyecto, en orden: (ícono, nombre, qué hace)
STEPS = {
    "tm": [("rest-api", "JSON", ("coordenadas", "coordinates")), ("fastapi", "FastAPI", ("recibe la petición", "takes the request")),
           ("openstreetmap", "OpenStreetMap", ("mapa de la zona", "local map")), ("python", "Python", ("dibuja la imagen", "draws the image"))],
    "tk": [("nginx", "Nginx", ("recibe las visitas", "receives visits")), ("django", "Django", ("tickets, correo y PDF", "tickets, email, PDF")),
           ("sql-server", "SQL Server", ("guarda los datos", "stores the data"))],
    "cc": [("rest-api", "REST API", ("Círculo de Crédito", "Círculo de Crédito")), ("python", "Python", ("consulta y convierte", "queries and converts")),
           ("document", "ReportLab", ("arma el PDF", "builds the PDF"))],
    "db": [("document", "CSV", ("clientes y pedidos", "customers, orders")), ("duckdb", "DuckDB", ("base de datos local", "local database")),
           ("dbt", "dbt", ("modelos SQL y pruebas", "SQL models, tests")), ("data-mart", "Data marts", ("listos para analizar", "ready for analysis"))],
}

JOBS = [
    (("Ene 2024 – hoy", "Jan 2024 – present"), ("experis", "grupo-modelo"), "Sr. Data Engineer", ("Experis IT / Grupo Modelo, remoto", "Experis IT / Grupo Modelo, remote"), [
        ("Diseño y optimizo pipelines en Azure Data Factory y Databricks (PySpark), desde Raw hasta Gold, con cargas incrementales y validaciones.",
         "I design and optimize pipelines in Azure Data Factory and Databricks (PySpark), from Raw to Gold, with incremental loads and validation."),
        ("Orquesto los flujos con Apache Airflow: dependencias, reintentos, monitoreo y alertas.",
         "I orchestrate workflows with Apache Airflow: dependencies, retries, monitoring and alerting."),
        ("Automatizo pruebas y despliegues con GitHub Actions, y configuro los clusters de Spark cuidando rendimiento y costo.",
         "I automate tests and deployments with GitHub Actions, and configure Spark clusters for performance and cost."),
        ("Llevo el proceso completo, hasta los data marts y los reportes de Power BI.",
         "I own the process end to end, through to data marts and Power BI reports.")]),
    (("May 2022 – dic 2023", "May 2022 – Dec 2023"), ("cya",), "Data Engineer & Technical Lead", ("C&A México, híbrido", "C&A México, hybrid"), [
        ("Lideré un equipo de especialistas en procesamiento de datos e integración entre sistemas.",
         "I led a team of specialists in data processing and system integration."),
        ("Automaticé procesos ETL con Oracle Data Integrator, Control-M y Python en Linux.",
         "I automated ETL processes with Oracle Data Integrator, Control-M and Python on Linux."),
        ("Implementé flujos ELT con dbt, con modelos incrementales y pruebas, que redujeron el tiempo de proceso.",
         "I implemented ELT workflows in dbt, with incremental models and tests, that reduced processing time.")]),
    (("Nov 2020 – may 2022", "Nov 2020 – May 2022"), ("promedica-garcia",), "Jr. Data Analyst / Jr. Data Engineer", ("Promédica García", "Promédica García"), [
        ("Construí tableros de logística con Power BI, Excel (VBA) y Python.",
         "I built logistics dashboards with Power BI, Excel (VBA) and Python."),
        ("Administré bases de datos SQL Server, con procedimientos almacenados y procesos ETL.",
         "I administered SQL Server databases, with stored procedures and ETL processes.")]),
]

CC_NODES = {"api": (30, 125, 100, "API"), "json": (260, 50, 110, "JSON"), "xml": (260, 125, 110, "XML"), "pdf": (260, 200, 110, "PDF")}
CC_EDGES = [("api", "json"), ("api", "xml"), ("api", "pdf")]
DBT_NODES = {"rc": (22, 80, 84, "raw"), "rp": (22, 170, 84, "raw"), "sc": (158, 80, 84, "stg"),
             "sp": (158, 170, 84, "stg"), "dim": (294, 80, 84, "dim"), "fct": (294, 170, 84, "fct")}
DBT_EDGES = [("rc", "sc"), ("rp", "sp"), ("sc", "dim"), ("sp", "dim"), ("sp", "fct")]

# Insignias oficiales: fecha, nombre, número de credencial, imagen y alto de la imagen (ancho 360)
BADGES = [
    (("Dic 2026", "Dec 2026"), "Generative AI Fundamentals", "202951998", "badge-generative-ai", 403),
    (("Nov 2026", "Nov 2026"), "Databricks Fundamentals", "170812104", "badge-databricks-fundamentals", 404),
]

# Diplomas: imagen, ancho, alto, título, quién lo emite, fecha y link para verificarlo (o None)
CERTS = [
    ("linux-udemy", 1000, 737, ("Curso completo de Linux: comandos y Shell Script", "Complete Linux Course: Command Line and Shell Scripting"),
     ("Udemy, 20.5 horas", "Udemy, 20.5 hours"), ("Dic 2023", "Dec 2023"), "https://ude.my/UC-37454224-b144-4622-9439-59930815eaf7"),
    ("oracle-odi", 1000, 679, "Oracle Data Integrator 12c: Integration and Administration",
     ("Oracle University, 40 horas", "Oracle University, 40 hours"), ("Oct 2022", "Oct 2022"), None),
]
AWARD = ("brazo-robotico", 960, 720, ("Primer lugar, concurso de proyectos modulares", "First place, modular project contest"),
         ("Brazo robótico planar maestro/esclavo. DIVEC Innovación, CUCEI", "Planar master/slave robotic arm. DIVEC Innovación, CUCEI"), ("Nov 2020", "Nov 2020"), None)


def versioned(html):
    """Agrega ?v=<huella> a cada archivo: si cambia, el navegador lo vuelve a pedir en vez de usar el guardado."""
    root = Path(__file__).parent / "public"
    mark = lambda m: f"{m[0]}?v={hashlib.sha256((root / m[0][1:]).read_bytes()).hexdigest()[:8]}"
    return re.sub(r"/(?:assets|cv)/[\w./-]+\.(?:css|js|webp|jpg|svg|pdf)", mark, html)


def page(i):
    pick = lambda v: e(v[i] if isinstance(v, tuple) else v)
    t = {k: e(v[i]) for k, v in T.items()}
    lang, path = ("es", "/es/") if i == 0 else ("en", "/")
    icon = lambda f: f'<img class="ico" src="/assets/tools/{f}.webp" width="96" height="96" alt="">'
    tools = lambda items: "".join(f'<span class="tool">{icon(f)}{n}</span>' for f, n in items)
    steps = lambda key, note="": (
        f'<div class="steps{" boxed" if note else ""}">{note}<ol>' + "".join(f'<li>{icon(f)}<span><strong>{n}</strong><small>{pick(d)}</small></span></li>' for f, n, d in STEPS[key]) + "</ol></div>")
    node = lambda img, name, small, id="", to="", extra="": (
        f'<li class="node"{f" id={chr(34)}{id}{chr(34)}" if id else ""}{f" data-to={chr(34)}{to}{chr(34)}" if to else ""}>{icon(img)}<span>{name}</span><small>{small}</small>{extra}</li>')
    stage = lambda name, *nodes: f'<div class="stage"><h3>{name}</h3><ul>{"".join(nodes)}</ul></div>'
    layers = '<div class="layers"><span class="b">Bronze</span><span class="s">Silver</span><span class="g">Gold</span></div>'
    proj = lambda thumb, name, text, diagram, links: (
        f'<article class="proj"><div class="thumb">{thumb}</div><div><h3>{name}</h3><p>{text}</p><div class="links">'
        + "".join(f'<a href="{u}" aria-label="{l}: {name}">{l}</a>' for l, u in links) + f"</div></div>{diagram}</article>")
    shot = lambda f, alt: f'<img src="/assets/{f}.webp" width="800" height="500" alt="{alt}">'

    def graph(alt, nodes, edges):
        """Diagrama pequeño: nodes = {id: (x, y, ancho, texto)}, edges = [(de, a)]."""
        lines = "".join(
            f'<path d="M{nodes[a][0] + nodes[a][2]} {nodes[a][1]}C{nodes[a][0] + nodes[a][2] + 22} {nodes[a][1]} {nodes[b][0] - 22} {nodes[b][1]} {nodes[b][0]} {nodes[b][1]}"/>'
            for a, b in edges)
        boxes = "".join(f'<rect x="{x}" y="{y - 25}" width="{w}" height="50" rx="9"/><text x="{x + w / 2}" y="{y + 8.5}">{e(n)}</text>'
                        for x, y, w, n in nodes.values())
        return f'<svg class="graph" viewBox="0 0 400 250" role="img" aria-label="{alt}">{lines}{boxes}</svg>'
    row = lambda mark, title, org, when, extra="": (
        f'<article class="row"><span class="mark">{mark}</span><div><h3>{title}</h3><p>{org}</p><p class="when">{when}</p>{extra}</div></article>')
    logo = lambda *names: "".join(f'<img src="/assets/logos/{n}.webp" width="168" height="168" alt="">' for n in names)
    jobs = "".join(row(logo(*m), pick(r), pick(o), pick(w), "<ul>" + "".join(f"<li>{pick(b)}</li>" for b in bs) + "</ul>")
                   for w, m, r, o, bs in JOBS)
    paper = lambda img, w, h, name, by, when, url: (
        f'<article class="paper"><a class="sheet" href="/assets/certs/{img}.webp" aria-label="{t["see"]}: {pick(name)}"><img src="/assets/certs/{img}.webp" width="{w}" height="{h}" alt=""></a>'
        f'<div><h3>{pick(name)}</h3><p>{pick(by)}</p><p class="when">{pick(when)}</p>'
        f'<div class="links"><a href="/assets/certs/{img}.webp">{t["see"]}</a>' + (f'<a href="{url}">{t["verify"]}</a>' if url else "") + "</div></div></article>")
    certs = "".join(paper(*c) for c in CERTS)
    # Encima de la portada: cada etapa se ilumina cuando le llega el dato
    pulse = ('<svg viewBox="0 0 1400 349" aria-hidden="true">'
             + "".join(f'<rect class="p{k}" x="{x}" y="64" width="162" height="149" rx="12"/>' for k, x in enumerate((403.5, 598, 792.5, 987, 1181.5)))
             + "".join(f'<circle class="d{k}" cx="{x}" cy="138.5" r="6"/>' for k, x in enumerate((566, 760, 955, 1149))) + "</svg>")
    badges = "".join(
        f'<a class="badge" href="https://credentials.databricks.com/{c}"><span class="shield {img}">'
        f'<img src="/assets/{img}.webp" width="360" height="{h}" alt=""></span>'
        f'<span><strong>{n}</strong><small>Databricks Academy, {pick(w)}</small><u>{t["verify"]}</u></span></a>'
        for w, n, c, img, h in BADGES)
    cedula = (
        f'<p>{t["ced"]}: <strong id="license">{e(CEDULA)}</strong></p><div class="links"><button id="copy" type="button" hidden data-done="{t["copied"]}" aria-live="polite">{t["copy"]}</button>'
        f'<a href="{SEP}" target="_blank" rel="noopener">{t["ced_v"]}</a></div>') if CEDULA else ""
    status = "" if date.today() > FOLIO_VENCE else (
        f'<article class="paper"><a class="sheet qr" href="{FOLIO_URL}" target="_blank" rel="noopener"><img src="/assets/qr-constancia.svg" width="160" height="160" alt="{t["con_qr"]}"></a>'
        f'<div><h3>{t["con"]}</h3><p>{t["con_by"]}</p><p class="when">{t["con_when"]}</p><div class="links"><a href="{FOLIO_URL}" target="_blank" rel="noopener">{t["con_v"]}</a></div></div></article>')
    more = "".join(f"<dt>{pick(k)}</dt><dd>{tools(v)}</dd>" for k, v in MORE)
    other = '<a href="/" lang="en" hreflang="en">English</a>' if i == 0 else '<a href="/es/" lang="es" hreflang="es">Español</a>'
    person = json.dumps({
        "@context": "https://schema.org", "@type": "Person", "name": "Eliseo Madrid", "jobTitle": "Sr. Data Engineer",
        "url": SITE, "image": f"{SITE}/assets/eliseo-madrid.webp", "sameAs": [LINKEDIN, GITHUB],
        "address": {"@type": "PostalAddress", "addressRegion": "Jalisco", "addressCountry": "MX"},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "Universidad de Guadalajara"},
        "knowsAbout": ["Azure Data Factory", "Databricks", "PySpark", "dbt", "Apache Airflow", "Power BI", "SQL"]}, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="en" href="{SITE}/">
<link rel="alternate" hreflang="es" href="{SITE}/es/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="profile">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="{SITE}/assets/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:url" content="{SITE}{path}">
<script type="application/ld+json">{person}</script>
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<script src="/assets/theme.js"></script>
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/site.js" defer></script>
</head>
<body>
<header class="bar"><div class="wrap">
<a class="home" href="#top">Eliseo Madrid</a>
<nav aria-label="{t['nav']}"><a href="#experience">{t['n_exp']}</a><a href="#projects">{t['n_proj']}</a><a href="#certs">{t['n_cert']}</a><a href="#skills">{t['n_tools']}</a></nav>
<div class="tools">{other}<button id="theme" type="button" hidden data-dark="{t['dark']}" data-light="{t['light']}"></button></div>
</div></header>
<div class="wrap cols" id="top">
<main>
<section class="card intro">
<div class="cover"><img src="/assets/cover.webp" width="1400" height="349" alt="{t['cover']}">{pulse}</div>
<img class="photo" src="/assets/eliseo-madrid.webp" width="400" height="400" alt="{t['photo']}">
<h1>Eliseo Madrid</h1>
<p class="headline">{t['headline']}</p>
<p class="when">{t['place']}</p>
<div class="cta"><a class="btn main" href="/cv/Eliseo_Madrid_CV.pdf" download>{t['cv']}</a><a class="btn" href="{LINKEDIN}">LinkedIn</a><a class="btn" href="{GITHUB}">GitHub</a></div>
</section>
<section class="card"><h2>{t['h_about']}</h2><p class="text">{t['lead']} {t['about']}</p></section>
<section class="card" id="experience"><h2>{t['h_exp']}</h2>{jobs}</section>
<section class="card" id="projects"><h2>{t['h_proj']}</h2>
<div class="grid">
{proj(shot('territory-thumb', t['tm_alt']), 'Territory Mapping', t['tm'], steps('tm'), [(t['code'], GITHUB + '/Territory_Mapping'), (t['code_api'], GITHUB + '/Territory_Mapping_API')])}
{proj(shot('tickets', t['tk_alt']), t['tk_n'], t['tk'], steps('tk', '<p class="note">' + icon('docker') + t['docker'] + '</p>'), [(t['live'], 'https://soporte.madridmoreno.com'), (t['code'], GITHUB + '/tickets')])}
{proj(graph(t['cc_alt'], CC_NODES, CC_EDGES), t['cc_n'], t['cc'], steps('cc'), [(t['code'], GITHUB + '/api-circulo-de-credito')])}
{proj(graph(t['db_alt'], DBT_NODES, DBT_EDGES), t['db_n'], t['db'], steps('db'), [(t['code'], GITHUB + '/dbt_practica')])}
</div>
</section>
<section class="card"><h2>{t['h_edu']}</h2>{row(logo('udg'), 'Universidad de Guadalajara', t['degree'], '2016 – 2021', cedula)}<div class="papers">{status}{paper(*AWARD)}</div></section>
<section class="card" id="certs"><h2>{t['h_cert']}</h2><div class="badges">{badges}</div><div class="papers">{certs}</div></section>
<section class="card" id="skills"><h2>{t['h_tools']}</h2><p class="when">{t['s_tools']}</p>
<div class="flow"><svg aria-hidden="true"></svg>
{stage(t['st1'], node('rest-api', 'REST APIs', t['rest'], to='adf'), node('sql-server', 'SQL Server', t['sqls'], to='adf'), node('oracle', 'Oracle', t['oracle'], to='odi'))}
{stage(t['st2'], node('data-factory', 'Azure Data Factory', t['adf'], 'adf', 'dbx'), node('oracle', 'Oracle Data Integrator', 'ETL', 'odi', 'dbt'))}
{stage(t['st3'], node('databricks', 'Databricks', 'PySpark, Delta Lake', 'dbx', 'mart pbi', layers), node('dbt', 'dbt', t['dbt'], 'dbt', 'mart'))}
{stage(t['st4'], node('power-bi', 'Power BI', t['pbi'], 'pbi'), node('data-mart', 'Data marts', t['mart'], 'mart'))}
</div>
<div class="orch"><span>{t['orch']}</span>{tools(ORCH)}</div>
<dl class="more">{more}</dl>
</section>
</main>
<aside>
<section class="card"><h2>{t['h_contact']}</h2><dl class="facts">
<dt>{t['mail']}</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
<dt>LinkedIn</dt><dd><a href="{LINKEDIN}">in/mxme980127</a></dd>
<dt>GitHub</dt><dd><a href="{GITHUB}">EliseoMx</a></dd></dl></section>
<section class="card"><h2>{t['h_lang']}</h2><dl class="facts"><dt>{t['es']}</dt><dd>{t['es_l']}</dd><dt>{t['en']}</dt><dd>{t['en_l']}</dd></dl></section>
</aside>
</div>
</body>
</html>
"""


for i, out in enumerate(("public/es/index.html", "public/index.html")):
    f = Path(__file__).parent / out
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(versioned(page(i)), encoding="utf-8")
    print("ok", out)

public = Path(__file__).parent / "public"
(public / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
(public / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                    f"<url><loc>{SITE}/</loc></url><url><loc>{SITE}/es/</loc></url></urlset>\n")
