from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!doctype html>
<html>
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Task Manager</title>
  <style>
    body { font-family: Arial; background:#f4f6f8; padding:20px; }
    .box { max-width:400px; margin:auto; background:white; padding:20px; border-radius:8px; }
    input, button { width:100%; padding:10px; margin-top:10px; }
    li { list-style:none; background:#e3e7eb; margin-top:5px; padding:8px; border-radius:4px; }
  </style>
</head>
<body>
  <div class="box">
    <h2>📝 Task Manager</h2>
    <form method="post">
      <input name="task" placeholder="Enter task" required>
      <button>Add</button>
    </form>
    <ul>
      {% for task in tasks %}
        <li>{{ task }}</li>
      {% endfor %}
    </ul>
  </div>
</body>
</html>
"""

tasks = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        tasks.append(request.form["task"])
    return render_template_string(HTML, tasks=tasks)

if __name__ == "__main__":
  import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)