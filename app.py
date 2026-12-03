import os
from flask import Flask, request, render_template_string, jsonify

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

HOME_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>WAF Input Testing Demo</title>
    <style>
        body {
            font-family: 'Segoe UI', Arial, sans-serif;
            max-width: 700px;
            margin: 60px auto;
            padding: 20px;
            background: #f1f5f9;
            color: #0f172a;
        }
        .card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-top: 4px solid #0078d4;
            border-radius: 10px;
            padding: 36px;
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06);
        }
        .badge {
            display: inline-block;
            background: #e0f2fe;
            color: #0369a1;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 0.5px;
            text-transform: uppercase;
            padding: 4px 10px;
            border-radius: 999px;
            margin-bottom: 14px;
        }
        h1 {
            margin: 0 0 12px;
            font-size: 28px;
            color: #0f172a;
        }
        p {
            color: #475569;
            line-height: 1.6;
            margin: 0 0 24px;
        }
        .scenarios {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-bottom: 28px;
        }
        .pill {
            background: #f8fafc;
            border: 1px solid #cbd5e1;
            color: #334155;
            font-size: 13px;
            font-weight: 600;
            padding: 6px 12px;
            border-radius: 6px;
        }
        .btn {
            display: inline-block;
            background: #0078d4;
            color: #ffffff;
            font-weight: 600;
            text-decoration: none;
            padding: 12px 24px;
            border-radius: 6px;
            transition: background 0.15s ease;
        }
        .btn:hover {
            background: #106ebe;
        }
    </style>
</head>
<body>
    <div class="card">
        <span class="badge">Azure Security Lab</span>
        <h1>WAF Input Testing Demo</h1>
        <p>Evaluate how your Web Application Firewall inspects, allows, or blocks incoming HTTP POST payloads before they reach the backend application.</p>

        <div class="scenarios">
            <span class="pill">&#10003; Normal Traffic</span>
            <span class="pill">&#9888; XSS Payloads</span>
            <span class="pill">&#9888; SQL Injection Strings</span>
        </div>

        <a class="btn" href="/waf-test">Open WAF Test Form &rarr;</a>
    </div>
</body>
</html>
"""

WAF_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>WAF Input Test</title>
    <style>
        body {
            font-family: 'Segoe UI', Arial, sans-serif;
            max-width: 700px;
            margin: 40px auto;
            padding: 28px;
            background: #f1f5f9;
            color: #0f172a;
        }
        .top-link {
            display: inline-block;
            margin-bottom: 16px;
            color: #0078d4;
            font-size: 14px;
            font-weight: 600;
            text-decoration: none;
        }
        .top-link:hover {
            text-decoration: underline;
        }
        p, li {
            color: #334155;
        }
        label {
            font-weight: 600;
            color: #0f172a;
        }
        input, textarea {
            width: 100%;
            box-sizing: border-box;
            padding: 12px;
            margin: 8px 0 18px;
            background: #ffffff;
            color: #0f172a;
            border: 1px solid #cbd5e1;
            border-radius: 6px;
        }
        input:focus, textarea:focus {
            outline: none;
            border-color: #0078d4;
            box-shadow: 0 0 0 3px rgba(0, 120, 212, 0.15);
        }
        button {
            width: 100%;
            padding: 12px;
            margin: 8px 0 18px;
            background: #0078d4;
            color: #ffffff;
            font-weight: bold;
            border: none;
            border-radius: 6px;
            cursor: pointer;
        }
        button:hover {
            background: #106ebe;
        }
        .result {
            background: #ffffff;
            border-left: 4px solid #16a34a;
            padding: 15px;
            border-radius: 6px;
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.06);
            overflow-wrap: anywhere;
        }
        pre {
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            padding: 10px;
            border-radius: 4px;
            color: #0f172a;
            overflow-x: auto;
        }
    </style>
</head>
<body>
    <a class="top-link" href="/">&larr; Back to Home</a>
    <h1>WAF Input Testing Lab</h1>
    <p>Submit input and observe whether the WAF allows or blocks the request.</p>

    <form method="POST" action="/waf-test">
        <label>Name</label>
        <input name="name" maxlength="80" required>

        <label>Message / Test Input</label>
        <textarea name="message" rows="4" maxlength="1000"
                  required></textarea>

        <button type="submit">Submit</button>
    </form>

    {% if submitted %}
        <div class="result">
            <h2>Request reached the application</h2>
            <p><strong>Name:</strong> {{ name }}</p>
            <p><strong>Input received:</strong></p>
            <pre>{{ message }}</pre>
        </div>
    {% endif %}

    <h3>Suggested test inputs</h3>
    <ul>
        <li>Normal: hello team</li>
        <li>XSS-like: &lt;script&gt;alert(1)&lt;/script&gt;</li>
        <li>SQL-like: ' OR '1'='1</li>
    </ul>
    <p>Input is displayed as text. No SQL database is connected.</p>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HOME_PAGE)

@app.route("/waf-test", methods=["GET", "POST"])
def waf_test():
    name = ""
    message = ""
    submitted = False

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not message:
            return "Name and message are required.", 400

        if len(name) > 80 or len(message) > 1000:
            return "Input too long.", 413

        submitted = True

    # Jinja auto-escapes values; input is not executed as HTML or JavaScript.
    return render_template_string(
        WAF_PAGE,
        name=name,
        message=message,
        submitted=submitted
    )

@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
