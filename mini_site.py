import webbrowser
from pathlib import Path

def compter():
    html, i = "", 1
    while i <= 5:
        html, i = html + f"<li>{i}</li>", i + 1
    return html

def lister_fruits():
    html = ""
    for fruit in ["Pomme", "Banane", "Kiwi"]:
        html += f"<li>{fruit}</li>"
    return html

page = f"""<meta charset="utf-8">
<h1>Mon mini site</h1>
<h2>Boucle while</h2><ul>{compter()}</ul>
<h2>Boucle for</h2><ul>{lister_fruits()}</ul>"""

fichier = Path("site.html").resolve()
fichier.write_text(page, encoding="utf-8")
webbrowser.open(fichier.as_uri())
