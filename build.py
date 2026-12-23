"""Genera public/index.html (español) y public/en/index.html (inglés).

Para cambiar un texto, edítalo aquí en los dos idiomas y ejecuta: python3 build.py
"""
from html import escape as e
from pathlib import Path

SITE = "https://madridmoreno.com"
GITHUB = "https://github.com/EliseoMx"
LINKEDIN = "https://www.linkedin.com/in/mxme980127/"

# Cada texto es (español, inglés)
T = {
    "title": ("Eliseo Madrid, Sr. Data Engineer", "Eliseo Madrid, Sr. Data Engineer"),
    "desc": ("Data Engineer en Jalisco, México. Pipelines de datos con Azure, Databricks, PySpark, dbt y Airflow.",
             "Data Engineer in Jalisco, Mexico. Data pipelines with Azure, Databricks, PySpark, dbt and Airflow."),
    "n_tools": ("Herramientas", "Tools"), "n_proj": ("Proyectos", "Projects"),
    "n_exp": ("Experiencia", "Experience"), "n_cert": ("Certificaciones", "Certifications"),
    "nav": ("Secciones", "Sections"),
    "dark": ("Modo oscuro", "Dark mode"), "light": ("Modo claro", "Light mode"),
    "lead": ("Soy Sr. Data Engineer en Jalisco, México. Construyo los pipelines que llevan los datos desde su origen hasta el reporte, y trabajo con datos desde 2020.",
             "I'm a Sr. Data Engineer in Jalisco, Mexico. I build the pipelines that take data from its source to the report, and I've worked with data since 2020."),
    "h_tools": ("Con qué trabajo", "What I work with"),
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
    "h_exp": ("Experiencia", "Experience"), "h_cert": ("Certificaciones y estudios", "Certifications and education"),
    "cred": ("Credencial", "Credential"),
    "h_contact": ("¿Hablamos?", "Let's talk"),
    "contact": ("La forma más fácil de encontrarme es LinkedIn. Hablo español e inglés (B2).",
                "The easiest way to reach me is LinkedIn. I speak Spanish and English (B2)."),
}

MORE = [
    (("Lenguajes", "Languages"), "Python, PySpark, SQL, Shell"),
    (("Datos", "Data"), "Apache Spark, Delta Lake, Medallion, Power Automate, DuckDB"),
    (("Aplicaciones", "Applications"), "Django, FastAPI, Docker, Linux"),
]

JOBS = [
    (("Ene 2024 – hoy", "Jan 2024 – present"), "Sr. Data Engineer", ("Experis IT / Grupo Modelo, remoto", "Experis IT / Grupo Modelo, remote"), [
        ("Diseño y optimizo pipelines en Azure Data Factory y Databricks (PySpark), desde Raw hasta Gold, con cargas incrementales y validaciones.",
         "I design and optimize pipelines in Azure Data Factory and Databricks (PySpark), from Raw to Gold, with incremental loads and validation."),
        ("Orquesto los flujos con Apache Airflow: dependencias, reintentos, monitoreo y alertas.",
         "I orchestrate workflows with Apache Airflow: dependencies, retries, monitoring and alerting."),
        ("Automatizo pruebas y despliegues con GitHub Actions, y configuro los clusters de Spark cuidando rendimiento y costo.",
         "I automate tests and deployments with GitHub Actions, and configure Spark clusters for performance and cost."),
        ("Llevo el proceso completo, hasta los data marts y los reportes de Power BI.",
         "I own the process end to end, through to data marts and Power BI reports.")]),
    (("May 2022 – dic 2023", "May 2022 – Dec 2023"), "Data Engineer & Technical Lead", ("C&A México, híbrido", "C&A México, hybrid"), [
        ("Lideré un equipo de especialistas en procesamiento de datos e integración entre sistemas.",
         "I led a team of specialists in data processing and system integration."),
        ("Automaticé procesos ETL con Oracle Data Integrator, Control-M y Python en Linux.",
         "I automated ETL processes with Oracle Data Integrator, Control-M and Python on Linux."),
        ("Implementé flujos ELT con dbt, con modelos incrementales y pruebas, que redujeron el tiempo de proceso.",
         "I implemented ELT workflows in dbt, with incremental models and tests, that reduced processing time.")]),
    (("Nov 2020 – may 2022", "Nov 2020 – May 2022"), "Jr. Data Analyst / Jr. Data Engineer", ("Promedica García", "Promedica García"), [
        ("Construí tableros de logística con Power BI, Excel (VBA) y Python.",
         "I built logistics dashboards with Power BI, Excel (VBA) and Python."),
        ("Administré bases de datos SQL Server, con procedimientos almacenados y procesos ETL.",
         "I administered SQL Server databases, with stored procedures and ETL processes.")]),
]

CERTS = [
    (("Dic 2026", "Dec 2026"), "Generative AI Fundamentals", "Databricks Academy", "202951998"),
    (("Ene 2026", "Jan 2026"), "Databricks Fundamentals", "Databricks Academy", "170812104"),
    (("Dic 2023", "Dec 2023"), "Complete Linux Course: Command Line and Shell Scripting", ("Udemy, 20.5 horas", "Udemy, 20.5 hours"), None),
    (("Oct 2022", "Oct 2022"), "Oracle Data Integrator 12c: Integration and Administration", ("Certificado de finalización", "Certificate of completion"), None),
    (("2016 – 2021", "2016 – 2021"), ("Ingeniería en Robótica", "B.S. in Robotics Engineering"), "Universidad de Guadalajara", None),
    (("Nov 2020", "Nov 2020"), ("Ganador del concurso de proyectos modulares", "Winner, modular project contest"), "Universidad de Guadalajara", None),
]


def page(i):
    pick = lambda v: e(v[i] if isinstance(v, tuple) else v)
    t = {k: e(v[i]) for k, v in T.items()}
    lang, path = ("es", "/") if i == 0 else ("en", "/en/")
    node = lambda name, small, id="", to="", extra="": (
        f'<li class="node"{f" id={chr(34)}{id}{chr(34)}" if id else ""}{f" data-to={chr(34)}{to}{chr(34)}" if to else ""}>{name}<small>{small}</small>{extra}</li>')
    stage = lambda name, *nodes: f'<div class="stage"><h3>{name}</h3><ul>{"".join(nodes)}</ul></div>'
    layers = '<div class="layers"><span class="b">Bronze</span><span class="s">Silver</span><span class="g">Gold</span></div>'
    proj = lambda name, text, tech, links: (
        f'<article class="proj"><h3>{name}</h3><p>{text}</p><p class="tech">{tech}</p><div class="links">'
        + "".join(f'<a href="{u}" aria-label="{l}: {name}">{l}</a>' for l, u in links) + "</div></article>")
    jobs = "".join(
        f'<article class="job"><div class="when">{pick(w)}</div><div><h3>{pick(r)}</h3><p class="org">{pick(o)}</p><ul>'
        + "".join(f"<li>{pick(b)}</li>" for b in bs) + "</ul></div></article>" for w, r, o, bs in JOBS)
    certs = "".join(
        f'<li><span class="when">{pick(w)}</span><div><strong>{pick(n)}</strong><small>{pick(by)}'
        + (f". {t['cred']} {c}" if c else "") + "</small></div></li>" for w, n, by, c in CERTS)
    more = "".join(f"<dt>{pick(k)}</dt><dd>{e(v)}</dd>" for k, v in MORE)
    other = '<a href="/en/" lang="en" hreflang="en">English</a>' if i == 0 else '<a href="/" lang="es" hreflang="es">Español</a>'
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="es" href="{SITE}/">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<meta property="og:type" content="profile">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{SITE}{path}">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<script src="/assets/theme.js"></script>
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/site.js" defer></script>
</head>
<body>
<header class="wrap top">
<nav aria-label="{t['nav']}"><a href="#tools">{t['n_tools']}</a><a href="#projects">{t['n_proj']}</a><a href="#experience">{t['n_exp']}</a><a href="#certs">{t['n_cert']}</a></nav>
<div class="tools">{other}<button id="theme" type="button" hidden data-dark="{t['dark']}" data-light="{t['light']}"></button></div>
</header>
<main class="wrap">
<div class="hero">
<h1>Eliseo Madrid</h1>
<p class="lead">{t['lead']}</p>
<div class="cta"><a class="btn main" href="{LINKEDIN}">LinkedIn</a><a class="btn" href="{GITHUB}">GitHub</a></div>
</div>
<section id="tools">
<h2>{t['h_tools']}</h2>
<p class="sub">{t['s_tools']}</p>
<div class="flow"><svg aria-hidden="true"></svg>
{stage(t['st1'], node('REST APIs', t['rest'], to='adf'), node('SQL Server', t['sqls'], to='adf'), node('Oracle', t['oracle'], to='odi'))}
{stage(t['st2'], node('Azure Data Factory', t['adf'], 'adf', 'dbx'), node('Oracle Data Integrator', 'ETL', 'odi', 'dbt'))}
{stage(t['st3'], node('Databricks', 'PySpark, Delta Lake', 'dbx', 'mart pbi', layers), node('dbt', t['dbt'], 'dbt', 'mart'))}
{stage(t['st4'], node('Power BI', t['pbi'], 'pbi'), node('Data marts', t['mart'], 'mart'))}
</div>
<div class="orch"><span>{t['orch']}</span><strong>Apache Airflow</strong><strong>Control-M</strong><strong>GitHub Actions</strong></div>
<dl class="more">{more}</dl>
</section>
<section id="projects">
<h2>{t['h_proj']}</h2>
<p class="sub">{t['s_proj']}</p>
<div class="feature">
<img src="/assets/territory-mapping.webp" width="1100" height="880" alt="{t['tm_alt']}">
{proj('Territory Mapping', t['tm'], 'Python, FastAPI, OpenStreetMap', [(t['code'], GITHUB + '/Territory_Mapping'), (t['code_api'], GITHUB + '/Territory_Mapping_API')])}
</div>
<div class="list">
{proj(t['tk_n'], t['tk'], 'Django, SQL Server, Docker, Nginx', [(t['code'], GITHUB + '/tickets'), (t['live'], 'https://soporte.madridmoreno.com')])}
{proj(t['cc_n'], t['cc'], 'Python, ReportLab', [(t['code'], GITHUB + '/api-circulo-de-credito')])}
{proj(t['db_n'], t['db'], 'dbt, DuckDB, SQL', [(t['code'], GITHUB + '/dbt_practica')])}
</div>
</section>
<section id="experience"><h2>{t['h_exp']}</h2>{jobs}</section>
<section id="certs"><h2>{t['h_cert']}</h2><ul class="certs">{certs}</ul></section>
</main>
<footer><div class="wrap"><h2>{t['h_contact']}</h2><p>{t['contact']}</p>
<div class="cta"><a class="btn main" href="{LINKEDIN}">LinkedIn</a><a class="btn" href="{GITHUB}">GitHub</a></div></div></footer>
</body>
</html>
"""


for i, out in enumerate(("public/index.html", "public/en/index.html")):
    f = Path(__file__).parent / out
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(page(i), encoding="utf-8")
    print("ok", out)
