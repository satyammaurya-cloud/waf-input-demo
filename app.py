import os
import uuid
from flask import Flask, request, render_template_string, jsonify

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


def get_waf_icon_svg() -> str:
    uid = uuid.uuid4().hex[:8]
    grad_blue = f"grad_blue_{uid}"
    grad_gray = f"grad_gray_{uid}"
    return f"""<svg class="waf-icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 18 18" aria-label="Azure WAF Icon"><defs><radialGradient id="{grad_blue}" cx="15013.284" cy="4584.191" r="56.626" gradientTransform="translate(-2243.333 -678.832) scale(0.15)" gradientUnits="userSpaceOnUse"><stop offset="0.183" stop-color="#5ea0ef"/><stop offset="1" stop-color="#0078d4"/></radialGradient><linearGradient id="{grad_gray}" x1="4.022" y1="171.297" x2="3.991" y2="167.338" gradientTransform="translate(0 -160)" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ccc"/><stop offset="0.123" stop-color="#d7d7d7"/><stop offset="0.421" stop-color="#ebebeb"/><stop offset="0.716" stop-color="#f8f8f8"/><stop offset="1" stop-color="#fcfcfc"/></linearGradient></defs><path d="M13.9,15.5A8.512,8.512,0,0,1,3.4,2.1L3.5,2A8.521,8.521,0,0,1,13.9,15.5" fill="url(#{grad_blue})"/><path d="M2.1,10.5a25.824,25.824,0,0,0-.8,2.6l.6.9.6.6a14.249,14.249,0,0,1,1.1-3.5A2.529,2.529,0,0,1,2.1,10.5Z" fill="#83b9f9"/><path d="M3.1,5.9A13.655,13.655,0,0,1,2.4,3,7.551,7.551,0,0,0,1.3,4.4a10.548,10.548,0,0,0,.6,2.4A2.73,2.73,0,0,1,3.1,5.9Z" fill="#83b9f9"/><circle cx="4" cy="8.5" r="2.7" fill="url(#{grad_gray})"/><path d="M8,13.5a2.106,2.106,0,0,1,.5-1.3A9.2,9.2,0,0,1,6,10.3a2.751,2.751,0,0,1-1.5.8A19.2,19.2,0,0,0,6,12.5a8.175,8.175,0,0,0,2,1.2Z" fill="#83b9f9"/><path d="M14.3,13.7a13.329,13.329,0,0,1-2.8-.3v.1a1.656,1.656,0,0,1-.5,1.2,12.967,12.967,0,0,0,3.4.2c.4-.4.8-.9,1.2-1.3A5.283,5.283,0,0,1,14.3,13.7Z" fill="#83b9f9"/><circle cx="9.8" cy="13.5" r="1.8" fill="none"/><path d="M9.3,4.9a13.468,13.468,0,0,1,5.9-1.4,6.73,6.73,0,0,0-1.5-1.4A15.335,15.335,0,0,0,9,3.2a9.25,9.25,0,0,0-1,.5A18.723,18.723,0,0,1,6,.8a1.9,1.9,0,0,0-.9.3A21.123,21.123,0,0,0,7.2,4.2,9.841,9.841,0,0,0,5,5.9,2.85,2.85,0,0,1,6.3,7,8.961,8.961,0,0,1,8.2,5.5a22.363,22.363,0,0,0,3.7,3.2,2.075,2.075,0,0,1,.6-1A27.892,27.892,0,0,1,9.3,4.9Z" fill="#83b9f9"/><circle cx="13.8" cy="9.1" r="1.9" fill="#f2f2f2"/><path d="M17,10.4c-.1-.1-.2-.1-.3-.2h0c-.1-.1-.2-.1-.3-.2h-.1L16,9.8h-.1l-.3-.2a1.456,1.456,0,0,1-.6.9c.1.1.2.1.4.2h.1c.1.1.2.1.3.2h0c.3.2.6.3.9.5h0c.1-.3.2-.7.3-1Z" fill="#83b9f9"/><circle cx="4" cy="8.5" r="2.7" fill="#f2f2f2"/><circle cx="9.8" cy="13.5" r="1.8" fill="#f2f2f2"/><path d="M5.2,10.5H17.3c.2,0,.5.2.5.4v6.4a.536.536,0,0,1-.5.5H5.2a.458.458,0,0,1-.4-.5V11A.458.458,0,0,1,5.2,10.5Z" fill="#821010"/><rect x="5.3" y="11.3" width="3.6" height="1.6" fill="#e62323"/><rect x="9.5" y="11.3" width="3.6" height="1.6" fill="#ff7381"/><rect x="13.6" y="11.3" width="3.6" height="1.6" fill="#e62323"/><rect x="5.3" y="13.4" width="1.5" height="1.6" fill="#e62323"/><rect x="15.7" y="13.4" width="1.5" height="1.6" fill="#ff7381"/><rect x="7.4" y="13.4" width="3.6" height="1.6" fill="#ff7381"/><rect x="11.5" y="13.4" width="3.6" height="1.6" fill="#e62323"/><rect x="5.3" y="15.5" width="3.6" height="1.6" fill="#e62323"/><rect x="9.5" y="15.5" width="3.6" height="1.6" fill="#ff7381"/><rect x="13.6" y="15.5" width="3.6" height="1.6" fill="#e62323"/></svg>"""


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
        .header-row {
            display: flex;
            align-items: center;
            gap: 14px;
            margin-bottom: 14px;
        }
        .waf-icon {
            width: 44px;
            height: 44px;
            flex-shrink: 0;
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
        <div class="header-row">
            {{ waf_icon | safe }}
            <span class="badge">Azure Security Lab</span>
        </div>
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
        .page-title {
            display: flex;
            align-items: center;
            gap: 12px;
            margin: 0 0 8px;
        }
        .waf-icon {
            width: 36px;
            height: 36px;
            flex-shrink: 0;
        }
        h1 {
            margin: 0;
            font-size: 28px;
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
    <a class="top-link" href="/">&larr; Back to Home</a>
    <div class="page-title">
        {{ waf_icon | safe }}
        <h1>WAF Input Testing Lab</h1>
    </div>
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
    return render_template_string(HOME_PAGE, waf_icon=get_waf_icon_svg())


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
        waf_icon=get_waf_icon_svg(),
        name=name,
        message=message,
        submitted=submitted,
    )


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
