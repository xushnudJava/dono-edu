from pathlib import Path
import re
import shutil

app = Path("frontend/src/App.jsx")
css = Path("frontend/src/App.css")

if not app.exists() or not css.exists():
    raise SystemExit("Xatolik: App.jsx yoki App.css topilmadi.")

code = app.read_text()
style = css.read_text()

# Backup
shutil.copy2(app, "frontend/src/App.jsx.backup")
shutil.copy2(css, "frontend/src/App.css.backup")

# Image paths
if "const IMAGE_BASE" not in code:
    code = code.replace(
        "const levelNames",
        """const IMAGE_BASE = `${import.meta.env.BASE_URL}images/`;

const topicImages = {
    'sonli-ifoda': 'sonli_ifoda.jpg',
    'harfli-ifoda': 'harfli_ifoda.jpg',
    'tenglama-1': 'tenglama-1.jpg',
    'tenglama-2': 'tenglama-2.jpg',
    'tengsizlik-1': 'tengsizlik-1.jpg',
    'tengsizlik-2': 'tengsizlik-2.jpg'
};

const levelNames"""
    )

# Logo replacements
code, logo_count = re.subn(
    r'<(?:div|span) className="logo-icon">📚</(?:div|span)>',
    '<img className="header-logo" src={`${IMAGE_BASE}head.jpg`} alt="Dono Edu" />',
    code
)

# Topic card image replacement
pattern = r'<div className="topic-icon">[\s\S]*?</div>'
replacement = """<div className="topic-image">
    <img
        src={`${IMAGE_BASE}${topicImages[item.id]}`}
        alt={item.title}
        loading="lazy"
    />
</div>"""

code, topic_count = re.subn(pattern, replacement, code, count=1)

# Hero: add image inside existing hero-art
hero_count = 0
if 'className="hero-art"' in code and 'hero-logo-image' not in code:
    code = code.replace(
        '<div className="hero-art">',
        """<div className="hero-art">
    <img
        className="hero-logo-image"
        src={`${IMAGE_BASE}head.jpg`}
        alt="Dono Edu"
    />""",
        1
    )
    hero_count = 1

# Control test image: add before control test setup section if identifiable
control_count = 0
if 'className="control-test-image"' not in code:
    marker = '<div className="teacher-settings-title">'
    if marker in code:
        code = code.replace(
            marker,
            """<img
    className="control-test-image"
    src={`${IMAGE_BASE}nazorat.jpg`}
    alt="Nazorat ishi"
/>
<div className="teacher-settings-title">""",
            1
        )
        control_count = 1

# CSS
style += """

/* DONO EDU BRANDING */
.auth-logo {
    width: 190px;
    height: 115px;
    margin: 0 auto 18px;
    display: flex;
    align-items: center;
    justify-content: center;
}
.auth-logo img {
    width: 100%;
    height: 100%;
    object-fit: contain;
}
.header-logo {
    width: 155px;
    height: 58px;
    object-fit: contain;
    display: block;
}
.hero-logo-image {
    width: 100%;
    max-width: 420px;
    max-height: 310px;
    object-fit: contain;
    border-radius: 22px;
    position: relative;
    z-index: 2;
}
.topic-image {
    width: 100%;
    height: 175px;
    overflow: hidden;
    border-radius: 15px;
    background: #f4f7fc;
}
.topic-image img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    transition: transform .3s ease;
}
.topic-card:hover .topic-image img {
    transform: scale(1.04);
}
.control-test-image {
    width: 100%;
    max-height: 260px;
    object-fit: contain;
    border-radius: 16px;
    margin: 15px 0;
    display: block;
}
@media (max-width: 620px) {
    .header-logo { width: 115px; height: 48px; }
    .hero-logo-image { max-width: 290px; max-height: 220px; }
    .topic-image { height: 145px; }
    .auth-logo { width: 160px; height: 100px; }
}
"""

app.write_text(code)
css.write_text(style)

print("\\nBranding patch bajarildi.")
print("Logo joylari almashtirildi:", logo_count)
print("Mavzu rasmi joyi almashtirildi:", topic_count)
print("Hero rasmi qo‘shildi:", hero_count)
print("Nazorat rasmi qo‘shildi:", control_count)
print("\\nBackup: App.jsx.backup va App.css.backup")
if topic_count == 0:
    print("DIQQAT: topic-icon topilmadi. Mavzu kartasi avtomatik o‘zgarmagan.")
if logo_count == 0:
    print("DIQQAT: eski logo belgisi topilmadi.")
