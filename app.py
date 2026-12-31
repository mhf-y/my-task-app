from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)

# Data is kept in memory, so it resets when the app restarts
tasks = [{"title": "Write Dockerfile", "owner": "Ali", "done": True},
         {"title": "Set up Jenkins", "owner": "Sara", "done": False}]
members = ["Ali", "Sara"]

PAGE = """
<!doctype html>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>My Task App SOME ISSUE HERE PLEASE RESTOER</title>
<style>
*{box-sizing:border-box}
body{font-family:system-ui,sans-serif;background:#f1f5f9;color:#1e293b;max-width:640px;margin:auto;padding:24px 16px}
h1{color:#4f46e5;margin:0 0 16px}
h2{font-size:1.05rem;margin:0 0 12px}
section{background:#fff;border-radius:14px;padding:18px;margin-bottom:16px;box-shadow:0 2px 10px #0f172a14}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;text-align:center}
.stats div{background:#eef2ff;border-radius:10px;padding:12px}
.stats b{display:block;font-size:1.8rem;color:#4f46e5}
section>form{display:flex;flex-wrap:wrap;gap:8px}
input,select{padding:10px;border:1px solid #cbd5e1;border-radius:8px;font:inherit}
input{flex:1;min-width:150px}
button{background:#4f46e5;color:#fff;border:0;border-radius:8px;padding:10px 16px;font:inherit;cursor:pointer}
button:hover{background:#4338ca}
ul{list-style:none;padding:0;margin:12px 0 0}
li{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:10px 0;border-top:1px solid #e2e8f0}
li form button{background:#16a34a;padding:6px 12px}
s{color:#94a3b8}
</style>
<h1>My Task App</h1>
<section><h2>Dashboard</h2>
<div class="stats">
<div><b>{{ tasks|length }}</b>Total</div>
<div><b>{{ done }}</b>Done</div>
<div><b>{{ tasks|length - done }}</b>Pending</div>
</div>
</section>
<section><h2>Tasks</h2>
<form method="post" action="/tasks">
<input name="title" placeholder="New task" required>
<select name="owner">{% for m in members %}<option>{{ m }}</option>{% endfor %}</select>
<button>Add task</button>
</form>
<ul>{% for t in tasks %}
<li><span>{% if t.done %}<s>{{ t.title }}</s>{% else %}{{ t.title }}{% endif %} <small>({{ t.owner }})</small></span>
{% if not t.done %}<form method="post" action="/done/{{ loop.index0 }}"><button>Done</button></form>{% endif %}
</li>{% endfor %}</ul>
</section>
<section><h2>Team</h2>
<form method="post" action="/members">
<input name="name" placeholder="Member name" required>
<button>Add member</button>
</form>
<ul>{% for m in members %}<li>{{ m }}</li>{% endfor %}</ul>
</section>
"""

@app.route("/")
def home():
    done = sum(t["done"] for t in tasks)
    return render_template_string(PAGE, tasks=tasks, members=members, done=done)

@app.post("/tasks")
def add_task():
    tasks.append({"title": request.form["title"], "owner": request.form["owner"], "done": False})
    return redirect("/")

@app.post("/done/<int:i>")
def complete(i):
    if i < len(tasks):
        tasks[i]["done"] = True
    return redirect("/")

@app.post("/members")
def add_member():
    members.append(request.form["name"])
    return redirect("/")

def test_add_task():
    client = app.test_client()
    client.post("/tasks", data={"title": "Buy milk", "owner": "Ali"})
    assert "Buy milk" in client.get("/").get_data(as_text=True)

def test_add_member():
    client = app.test_client()
    client.post("/members", data={"name": "Omar"})
    assert "Omar" in client.get("/").get_data(as_text=True)
