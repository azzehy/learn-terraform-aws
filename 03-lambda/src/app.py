
import json

def handler(event, context):

    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <title>Younes' Cloud Garden ☁️</title>

        <style>
            * {
                box-sizing: border-box;
                margin: 0;
                padding: 0;
            }

            body {
                font-family: 'Segoe UI', sans-serif;
                background: #f7f5ff;
                color: #393451;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 25px;
            }

            .container {
                background: white;
                max-width: 650px;
                width: 100%;
                padding: 40px;
                border-radius: 28px;
                box-shadow: 0 15px 50px #7770a51c;
            }

            .cloud {
                font-size: 55px;
                text-align: center;
                margin-bottom: 15px;
            }

            h1 {
                text-align: center;
                font-size: 30px;
                color: #7164b5;
            }

            .subtitle {
                text-align: center;
                color: #9991b0;
                margin: 12px 0 30px;
            }

            .status {
                background: #eaf8ef;
                color: #38865b;
                border-radius: 30px;
                padding: 9px 16px;
                width: fit-content;
                margin: 0 auto 30px;
                font-size: 13px;
            }

            .section {
                background: #faf9ff;
                padding: 20px;
                border-radius: 18px;
                margin-bottom: 18px;
            }

            h2 {
                font-size: 17px;
                margin-bottom: 12px;
                color: #7164b5;
            }

            p {
                line-height: 1.7;
                font-size: 14px;
                color: #77718d;
            }

            .skills {
                display: flex;
                flex-wrap: wrap;
                gap: 9px;
            }

            .skill {
                background: #eeeaff;
                color: #7164b5;
                padding: 8px 13px;
                border-radius: 12px;
                font-size: 13px;
            }

            .quote {
                text-align: center;
                margin-top: 25px;
                font-style: italic;
                color: #a49bbd;
                font-size: 14px;
            }

            footer {
                text-align: center;
                margin-top: 25px;
                font-size: 12px;
                color: #b4aec5;
            }
        </style>
    </head>

    <body>
        <div class="container">

            <div class="cloud">☁️</div>

            <h1>Hey, I'm Younes!</h1>

            <p class="subtitle">
                Engineering student · Cloud & DevOps enthusiast
            </p>

            <div class="status">
                ● Currently building my future
            </div>

            <div class="section">
                <h2>🌱 A little about me</h2>
                <p>
                    Computer science engineering student at
                    Polytech Nantes, pursuing a double degree
                    with ENSA El Jadida.
                    <br><br>
                    I love exploring infrastructure, automation,
                    distributed systems and everything happening
                    behind the scenes of modern applications.
                </p>
            </div>

            <div class="section">
                <h2>🛠️ My little toolbox</h2>
                <div class="skills">
                    <span class="skill">🐳 Docker</span>
                    <span class="skill">☸️ Kubernetes</span>
                    <span class="skill">☁️ AWS</span>
                    <span class="skill">🏗️ Terraform</span>
                    <span class="skill">🐧 Linux</span>
                    <span class="skill">⚙️ Jenkins</span>
                    <span class="skill">🐍 Python</span>
                    <span class="skill">🔧 Git</span>
                </div>
            </div>

            <div class="section">
                <h2>🚀 My current mission</h2>
                <p>
                    Turning infrastructure into code,
                    automating deployments, learning cloud
                    technologies and building things that
                    actually work.
                </p>
            </div>

            <div class="quote">
                "Small steps, big deployments." ✨
            </div>

            <footer>
                Made with curiosity and a little bit of caffeine ☕
                <br><br>
                © 2026 · Younes' Cloud Garden
            </footer>

        </div>
    </body>
    </html>
    """

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "text/html; charset=utf-8"
        },
        "body": html
    }
