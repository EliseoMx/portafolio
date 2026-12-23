"""Genera public/index.html (inglés, el principal) y public/es/index.html (español).

Para cambiar un texto, edítalo aquí en los dos idiomas y ejecuta: python3 build.py
"""
from html import escape as e
from pathlib import Path

SITE = "https://madridmoreno.com"
GITHUB = "https://github.com/EliseoMx"
EMAIL = "mxme980127@outlook.es"
LINKEDIN = "https://www.linkedin.com/in/mxme980127/"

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
    "photo": ("Retrato de Eliseo Madrid", "Portrait of Eliseo Madrid"),
    "headline": ("Sr. Data Engineer | Azure, Databricks, PySpark, dbt y Airflow", "Sr. Data Engineer | Azure, Databricks, PySpark, dbt and Airflow"),
    "place": ("Jalisco, México", "Jalisco, Mexico"),
    "h_about": ("Acerca de", "About"),
    "about": ("Me enfoco en automatizar procesos, cuidar la calidad de los datos y aprovechar mejor los recursos de TI. También he liderado equipos.",
              "I focus on automating processes, ensuring data quality and making better use of IT resources. I've also led teams."),
    "h_edu": ("Educación", "Education"),
    "degree": ("Ingeniería en Robótica", "B.S. in Robotics Engineering"),
    "award": ("Ganador del concurso de proyectos modulares, nov 2020", "Winner of the modular project contest, Nov 2020"),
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

MORE = [
    (("Lenguajes", "Languages"), "Python, PySpark, SQL, Shell"),
    (("Datos", "Data"), "Apache Spark, Delta Lake, Medallion, Power Automate, DuckDB"),
    (("Aplicaciones", "Applications"), "Django, FastAPI, Docker, Linux"),
]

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

# Insignias oficiales: fecha, nombre, número de credencial, imagen y alto de la imagen (ancho 360)
BADGES = [
    (("Dic 2026", "Dec 2026"), "Generative AI Fundamentals", "202951998", "badge-generative-ai", 403),
    (("Nov 2026", "Nov 2026"), "Databricks Fundamentals", "170812104", "badge-databricks-fundamentals", 404),
]

CERTS = [
    (("Dic 2023", "Dec 2023"), "Complete Linux Course: Command Line and Shell Scripting", ("Udemy, 20.5 horas", "Udemy, 20.5 hours")),
    (("Oct 2022", "Oct 2022"), "Oracle Data Integrator 12c: Integration and Administration", ("Certificado de finalización", "Certificate of completion")),
]


def page(i):
    pick = lambda v: e(v[i] if isinstance(v, tuple) else v)
    t = {k: e(v[i]) for k, v in T.items()}
    lang, path = ("es", "/es/") if i == 0 else ("en", "/")
    node = lambda name, small, id="", to="", extra="": (
        f'<li class="node"{f" id={chr(34)}{id}{chr(34)}" if id else ""}{f" data-to={chr(34)}{to}{chr(34)}" if to else ""}>{name}<small>{small}</small>{extra}</li>')
    stage = lambda name, *nodes: f'<div class="stage"><h3>{name}</h3><ul>{"".join(nodes)}</ul></div>'
    layers = '<div class="layers"><span class="b">Bronze</span><span class="s">Silver</span><span class="g">Gold</span></div>'
    proj = lambda name, text, tech, links: (
        f'<article class="proj"><h3>{name}</h3><p>{text}</p><p class="tech">{tech}</p><div class="links">'
        + "".join(f'<a href="{u}" aria-label="{l}: {name}">{l}</a>' for l, u in links) + "</div></article>")
    row = lambda mark, title, org, when, extra="": (
        f'<article class="row"><span class="mark">{mark}</span><div><h3>{title}</h3><p>{org}</p><p class="when">{when}</p>{extra}</div></article>')
    logo = lambda *names: "".join(f'<img src="/assets/logos/{n}.webp" width="168" height="168" alt="">' for n in names)
    jobs = "".join(row(logo(*m), pick(r), pick(o), pick(w), "<ul>" + "".join(f"<li>{pick(b)}</li>" for b in bs) + "</ul>")
                   for w, m, r, o, bs in JOBS)
    certs = "".join(row(m, pick(n), pick(by), pick(w)) for m, (w, n, by) in zip(("LX", "ODI"), CERTS))
    badges = "".join(
        f'<a class="badge" href="https://credentials.databricks.com/{c}"><span class="shield {img}">'
        f'<img src="/assets/{img}.webp" width="360" height="{h}" alt=""></span>'
        f'<span><strong>{n}</strong><small>Databricks Academy, {pick(w)}</small><u>{t["verify"]}</u></span></a>'
        for w, n, c, img, h in BADGES)
    more = "".join(f"<dt>{pick(k)}</dt><dd>{e(v)}</dd>" for k, v in MORE)
    other = '<a href="/" lang="en" hreflang="en">English</a>' if i == 0 else '<a href="/es/" lang="es" hreflang="es">Español</a>'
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
<meta property="og:image" content="{SITE}/assets/eliseo-madrid.webp">
<meta property="og:url" content="{SITE}{path}">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<script src="/assets/theme.js"></script>
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/site.js" defer></script>
</head>
<body>
<header class="bar"><div class="wrap">
<a class="home" href="#top">Eliseo Madrid</a>
<nav aria-label="{t['nav']}"><a href="#projects">{t['n_proj']}</a><a href="#experience">{t['n_exp']}</a><a href="#certs">{t['n_cert']}</a><a href="#skills">{t['n_tools']}</a></nav>
<div class="tools">{other}<button id="theme" type="button" hidden data-dark="{t['dark']}" data-light="{t['light']}"></button></div>
</div></header>
<div class="wrap cols" id="top">
<main>
<section class="card intro">
<svg class="cover" viewBox="0 0 800 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="800" height="200"/><path class="c1" d="M0 40C200 40 240 110 420 110S640 74 800 74"/><path class="c2" d="M0 100C180 100 260 124 420 124S640 100 800 100"/><path class="c3" d="M0 165C200 165 260 138 420 138S640 126 800 126"/></svg>
<img class="photo" src="/assets/eliseo-madrid.webp" width="400" height="400" alt="{t['photo']}">
<h1>Eliseo Madrid</h1>
<p class="headline">{t['headline']}</p>
<p class="when">{t['place']}</p>
<div class="cta"><a class="btn main" href="/cv/Eliseo_Madrid_CV.pdf" download>{t['cv']}</a><a class="btn" href="{LINKEDIN}">LinkedIn</a><a class="btn" href="{GITHUB}">GitHub</a></div>
</section>
<section class="card"><h2>{t['h_about']}</h2><p class="text">{t['lead']} {t['about']}</p></section>
<section class="card" id="projects"><h2>{t['h_proj']}</h2>
<div class="feature">
<img src="/assets/territory-mapping.webp" width="1100" height="880" alt="{t['tm_alt']}">
{proj('Territory Mapping', t['tm'], 'Python, FastAPI, OpenStreetMap', [(t['code'], GITHUB + '/Territory_Mapping'), (t['code_api'], GITHUB + '/Territory_Mapping_API')])}
</div>
{proj(t['tk_n'], t['tk'], 'Django, SQL Server, Docker, Nginx', [(t['code'], GITHUB + '/tickets'), (t['live'], 'https://soporte.madridmoreno.com')])}
{proj(t['cc_n'], t['cc'], 'Python, ReportLab', [(t['code'], GITHUB + '/api-circulo-de-credito')])}
{proj(t['db_n'], t['db'], 'dbt, DuckDB, SQL', [(t['code'], GITHUB + '/dbt_practica')])}
</section>
<section class="card" id="experience"><h2>{t['h_exp']}</h2>{jobs}</section>
<section class="card"><h2>{t['h_edu']}</h2>{row(logo('udg'), 'Universidad de Guadalajara', t['degree'], '2016 – 2021', f"<p class='text'>{t['award']}</p>")}</section>
<section class="card" id="certs"><h2>{t['h_cert']}</h2><div class="badges">{badges}</div>{certs}</section>
<section class="card" id="skills"><h2>{t['h_tools']}</h2><p class="when">{t['s_tools']}</p>
<div class="flow"><svg aria-hidden="true"></svg>
{stage(t['st1'], node('REST APIs', t['rest'], to='adf'), node('SQL Server', t['sqls'], to='adf'), node('Oracle', t['oracle'], to='odi'))}
{stage(t['st2'], node('Azure Data Factory', t['adf'], 'adf', 'dbx'), node('Oracle Data Integrator', 'ETL', 'odi', 'dbt'))}
{stage(t['st3'], node('Databricks', 'PySpark, Delta Lake', 'dbx', 'mart pbi', layers), node('dbt', t['dbt'], 'dbt', 'mart'))}
{stage(t['st4'], node('Power BI', t['pbi'], 'pbi'), node('Data marts', t['mart'], 'mart'))}
</div>
<div class="orch"><span>{t['orch']}</span><strong>Apache Airflow</strong><strong>Control-M</strong><strong>GitHub Actions</strong></div>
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
    f.write_text(page(i), encoding="utf-8")
    print("ok", out)
