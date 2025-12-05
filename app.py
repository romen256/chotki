from flask import Flask, session, render_template_string, request

app = Flask(__name__)
app.secret_key = "секретний_ключ"

@app.get("/")
def home():
    name = request.cookies.get("username")
    user_agent = request.headers.get("User-Agent")
    if "clicks" not in session:

        session["clicks"] = 0

    return render_template_string("""
    {{ name }} <br>
    {{ user_agent }}
    <h1>Кількість кліків: {{ clicks }}</h1>
    <a href="/click">Натисни!</a>

    """, clicks=session["clicks"], name = name, user_agent = user_agent)

@app.get("/click")
def click():
    session["clicks"] += 1
    return home()

@app.get("/cookies/")
def cookies():
    res = make_responce("Settings cookies")
    res.set_cookies("username", "Roma", max_age = 60 * 60 * 24 * 365 * 83)
    return res

@app.get("/exaple/<int:id>")
def example(id):
    return  f"Отримано число {id}"

@app.get("/examlpe/<string:text>")
def text(text):
    return f"Отримано текст {text}"

if __name__ == "__main__":
    app.run(debug=True, port=5008)