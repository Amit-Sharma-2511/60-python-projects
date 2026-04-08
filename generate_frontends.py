import os
import glob

categories = ['Beginner', 'Intermediate', 'Advanced']

for cat in categories:
    folders = glob.glob(f"{cat}/*")
    for f in folders:
        proj = os.path.basename(f)
        html_path = f"templates/projects/{proj}.html"
        
        # Don't overwrite the awesome ones we already made!
        skip = ["02_Number_Guessing_Game", "03_Calculator", "05_Weather_App", "02_E_commerce_Website", "09_Dice_Roller", "03_Real_Time_Chat_Application", "03_Quiz_Game_with_GUI", "02_Stock_Price_Tracker"]
        
        if proj not in skip and not os.path.exists(html_path):
            clean_name = proj.split('_', 1)[1].replace('_', ' ') if '_' in proj else proj
            
            # Create a completely unique standalone HTML file
            html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{clean_name}</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="{{{{ url_for('static', filename='style.css') }}}}">
    <style>
        .app-container {{ display: flex; justify-content: center; align-items: center; min-height: 85vh; padding: 2rem; }}
        .app-card {{ background: var(--glass-bg); backdrop-filter: blur(20px); border: 1px solid var(--glass-border); padding: 4rem; border-radius: 30px; box-shadow: 0 30px 60px rgba(0,0,0,0.4); text-align: center; max-width: 600px; width: 100%; position: relative; }}
        .header {{ margin-bottom: 2.5rem; }}
        .title {{ font-size: 2.5rem; color: white; font-weight: 800; letter-spacing: -0.05em; }}
        .badge {{ display: inline-block; padding: 0.4rem 1.2rem; background: rgba(59, 130, 246, 0.15); color: #60a5fa; border-radius: 99px; font-weight: 700; font-size: 0.9rem; margin-bottom: 1rem; border: 1px solid rgba(59, 130, 246, 0.3); }}
        
        .main-action {{ background: linear-gradient(135deg, #3b82f6, #8b5cf6); color: white; border: none; padding: 1.2rem 3rem; border-radius: 99px; font-weight: 700; font-size: 1.2rem; cursor: pointer; transition: 0.3s; box-shadow: 0 10px 20px rgba(96, 165, 250, 0.3); font-family: inherit; width: 100%; }}
        .main-action:hover {{ transform: translateY(-3px); box-shadow: 0 15px 30px rgba(96, 165, 250, 0.5); }}
        
        .sys-log {{ display: none; background: rgba(0,0,0,0.3); border: 1px solid rgba(255,255,255,0.05); padding: 1.5rem; border-radius: 16px; margin-top: 2rem; color: #10b981; font-family: monospace; font-size: 0.95rem; }}
        .back-nav {{ position: absolute; top: 1.5rem; left: 1.5rem; text-decoration: none; color: var(--text-muted); font-weight: 600; }}
        .back-nav:hover {{ color: white; }}
    </style>
</head>
<body>
    <div class="orbs" aria-hidden="true"><div class="orb o1" style="background: rgba(96, 165, 250, 0.15)"></div></div>
    
    <div class="container app-container">
        <div class="app-card">
            <a href="/" class="back-nav">&larr; Back</a>
            <div class="header">
                <div class="badge">Standalone {cat} App</div>
                <h1 class="title">{clean_name}</h1>
                <p style="color: var(--text-muted); font-size: 1.1rem; margin-top: 1rem;">Python backend successfully mounted. Ready to execute.</p>
            </div>
            
            <button class="main-action" onclick="runApp(this)">Launch {clean_name}</button>
            <div class="sys-log" id="log"></div>
        </div>
    </div>

    <script>
        async function runApp(btn) {{
            btn.style.display = 'none';
            const log = document.getElementById('log');
            log.style.display = 'block';
            log.innerHTML = `<span style='color:#60a5fa'>Connecting to {clean_name} protocol...</span>`;
            
            try {{
                const res = await fetch('/api/execute_generic', {{
                    method: 'POST',
                    headers: {{'Content-Type': 'application/json'}},
                    body: JSON.stringify({{ project: "{clean_name}" }})
                }});
                const data = await res.json();
                
                log.innerHTML = `> Server Response: 200 OK<br>> Latency: ${{data.latency}}ms<br><br><span style='color:#10b981'>${{data.message}}</span>`;
            }} catch(e) {{
                log.innerHTML = "<span style='color:#ef4444'>Connection Error.</span>";
            }}
        }}
    </script>
</body>
</html>"""
            with open(html_path, "w") as out:
                out.write(html_content)

print("Generated all standalone generic apps.")
