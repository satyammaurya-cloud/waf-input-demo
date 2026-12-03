import os
from flask import Flask, request, render_template_string, jsonify

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

@app.route("/")
def home():
    return """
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
                margin: 40px auto;
                padding: 28px;
                background: #f1f5f9;
                color: #0f172a;
            }
            a {
                color: #0078d4;
                font-weight: 600;
                text-decoration: none;
            }
            a:hover {
                text-decoration: underline;
            }
        </style>
    </head>
    <body>
        <h1>WAF Input Testing Demo</h1>
        <p>Test normal input, XSS-like strings, and SQL injection-like strings.</p>
        <p><a href="/waf-test">Open WAF Test Form &rarr;</a></p>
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
