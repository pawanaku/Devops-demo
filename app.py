from flask import Flask, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Pawan Kumar | DevOps Engineer</title>

  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
      font-family: system-ui, sans-serif;
    }

    body {
      background: #0f172a;
      color: #e2e8f0;
      line-height: 1.6;
    }

    .container {
      max-width: 900px;
      margin: auto;
      padding: 40px 20px;
    }

    header {
      padding: 60px 0 40px;
      border-bottom: 1px solid #1e293b;
    }

    h1 {
      font-size: 2.5rem;
      color: #38bdf8;
    }

    .subtitle {
      font-size: 1.2rem;
      color: #94a3b8;
      margin-top: 8px;
    }

    .links {
      margin-top: 20px;
      display: flex;
      gap: 12px;
      flex-wrap: wrap;
    }

    .btn {
      background: #38bdf8;
      color: #0f172a;
      padding: 10px 18px;
      border-radius: 6px;
      text-decoration: none;
      font-weight: 600;
    }

    .btn.outline {
      background: transparent;
      color: #38bdf8;
      border: 1px solid #38bdf8;
    }

    section {
      margin-top: 40px;
    }

    h2 {
      font-size: 1.4rem;
      color: #f8fafc;
      margin-bottom: 16px;
      border-left: 4px solid #38bdf8;
      padding-left: 10px;
    }

    .skills {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }

    .tag {
      background: #1e293b;
      color: #7dd3fc;
      padding: 6px 14px;
      border-radius: 20px;
    }

    .card {
      background: #1e293b;
      padding: 20px;
      border-radius: 8px;
      margin-bottom: 16px;
      border: 1px solid #334155;
    }

    .card h3 {
      color: #38bdf8;
      margin-bottom: 6px;
    }

    .card a {
      color: #7dd3fc;
      text-decoration: none;
    }

    footer {
      margin-top: 60px;
      padding-top: 20px;
      border-top: 1px solid #1e293b;
      text-align: center;
      color: #64748b;
    }
  </style>
</head>

<body>
  <div class="container">

    <header>
      <h1>Pawan Kumar</h1>

      <p class="subtitle">
        DevOps Engineer | Docker | CI/CD | GitHub Actions |
        Linux | OpenShift
      </p>

      <div class="links">
        <a class="btn"
           href="https://github.com/pawanaku/Devops-demo"
           target="_blank">GitHub</a>

        <a class="btn outline"
           href="https://www.linkedin.com/in/pawan-kumar-6a8104316"
           target="_blank">LinkedIn</a>

        <a class="btn outline"
           href="mailto:pawansinghlko84286@gmail.com">
           Email Me
        </a>
      </div>
    </header>

    <section>
      <h2>About Me</h2>

      <p>
        A results-driven IT professional with experience in
        infrastructure operations, OpenShift and Linux administration.
        Skilled in containerization, automation, system optimization
        and CI/CD pipeline implementation.

        Passionate about automating deployments, managing
        containerized applications and building reliable
        DevOps solutions using Docker, GitHub Actions, Git and Linux.
      </p>
    </section>

    <section>
      <h2>Technical Skills</h2>

      <div class="skills">
        <span class="tag">Linux / RHEL</span>
        <span class="tag">Git & GitHub</span>
        <span class="tag">Docker</span>
        <span class="tag">GitHub Actions</span>
        <span class="tag">OpenShift Admin</span>
        <span class="tag">Shell Scripting</span>
        <span class="tag">Python / Flask</span>
        <span class="tag">CI/CD Pipeline</span>
        <span class="tag">Kubernetes</span>
        <span class="tag">Infrastructure Support</span>
      </div>
    </section>

    <section>
      <h2>Projects</h2>

      <div class="card">
        <h3>Automated CI/CD Pipeline with Docker</h3>

        <p>
          Developed a Python Flask application and containerized
          it using Docker. Implemented automated build, syntax
          validation and container testing through GitHub Actions.
          Added a health check API for application monitoring.
        </p>

        <p style="margin-top:10px;">
          <a href="https://github.com/pawanaku/Devops-demo"
             target="_blank">
             View GitHub Repository
          </a>
        </p>
      </div>
    </section>

    <section>
      <h2>Application Health</h2>

      <div class="card">
        <h3>Flask Application Running</h3>
        <p>Application is deployed and ready for testing.</p>
        <p>Health API: /health</p>
      </div>
    </section>

    <footer>
      <p>
        © 2026 Pawan Kumar | DevOps Portfolio
      </p>
      <p>Built with Python Flask, Docker & GitHub Actions</p>
    </footer>

  </div>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML_PAGE)


@app.route("/health")
def health():
    return {
        "status": "healthy",
        "application": "DevOps Portfolio",
        "author": "Pawan Kumar"
    }, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

