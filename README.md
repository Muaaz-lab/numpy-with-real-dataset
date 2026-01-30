<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>NumPy Mini Projects | ULTRA PRO Portfolio</title>

  <style>
    :root{
      --bg1:#050816;
      --bg2:#0b1220;
      --card:rgba(255,255,255,0.05);
      --border:rgba(255,255,255,0.12);
      --text:#e5e7eb;
      --muted:#94a3b8;
      --accent:#38bdf8;
      --accent2:#a78bfa;
      --good:#22c55e;
      --warn:#f59e0b;
      --bad:#ef4444;
      --shadow: 0 18px 55px rgba(0,0,0,0.50);
      --radius: 22px;
      --glass: blur(12px);
      --codebg:#070a12;
    }

    body.light{
      --bg1:#f8fafc;
      --bg2:#eef2ff;
      --card:rgba(255,255,255,0.82);
      --border:rgba(15,23,42,0.10);
      --text:#0f172a;
      --muted:#475569;
      --shadow: 0 18px 55px rgba(15,23,42,0.12);
      --codebg:#0b1220;
    }

    *{box-sizing:border-box; margin:0; padding:0;}
    body{
      font-family: "Segoe UI", Arial, sans-serif;
      color: var(--text);
      background:
        radial-gradient(circle at 10% 10%, rgba(56,189,248,0.22), transparent 45%),
        radial-gradient(circle at 90% 90%, rgba(167,139,250,0.22), transparent 50%),
        linear-gradient(135deg, var(--bg1), var(--bg2));
      min-height: 100vh;
      transition: background 0.3s ease, color 0.3s ease;
    }

    /* Layout */
    .layout{
      display:grid;
      grid-template-columns: 290px 1fr;
      min-height: 100vh;
    }

    @media(max-width: 980px){
      .layout{grid-template-columns: 1fr;}
      .sidebar{position:relative; height:auto;}
    }

    /* Sidebar */
    .sidebar{
      position: sticky;
      top: 0;
      height: 100vh;
      padding: 18px 14px;
      border-right: 1px solid var(--border);
      background: rgba(255,255,255,0.03);
      backdrop-filter: var(--glass);
      overflow:auto;
    }

    .brand{
      padding: 14px 14px 12px;
      border-radius: 18px;
      background: linear-gradient(135deg, rgba(56,189,248,0.14), rgba(167,139,250,0.10));
      border: 1px solid var(--border);
      box-shadow: var(--shadow);
      margin-bottom: 12px;
    }

    .brand h1{
      font-size: 16px;
      font-weight: 900;
      letter-spacing: 0.2px;
    }

    .brand p{
      margin-top: 6px;
      font-size: 12.8px;
      color: var(--muted);
      line-height: 1.55;
    }

    .btn{
      cursor:pointer;
      border:none;
      padding: 10px 12px;
      border-radius: 14px;
      font-weight: 800;
      color: #08101f;
      background: linear-gradient(135deg, var(--accent), var(--accent2));
      box-shadow: 0 12px 30px rgba(56,189,248,0.16);
      transition: transform 0.15s ease, opacity 0.2s ease;
      display:flex;
      align-items:center;
      justify-content:center;
      gap:8px;
      user-select:none;
      width:100%;
      margin-top: 10px;
    }
    .btn:hover{transform: translateY(-1px);}
    .btn:active{transform: translateY(0px);}

    .btn.secondary{
      background: rgba(255,255,255,0.08);
      color: var(--text);
      border: 1px solid var(--border);
      box-shadow: none;
      backdrop-filter: var(--glass);
    }

    .nav{
      margin-top: 12px;
      display:flex;
      flex-direction: column;
      gap:8px;
    }

    .nav a{
      text-decoration:none;
      color: var(--text);
      padding: 10px 12px;
      border-radius: 14px;
      border: 1px solid rgba(255,255,255,0.08);
      background: rgba(15,23,42,0.35);
      transition: transform 0.15s ease, background 0.2s ease;
      font-weight: 800;
      font-size: 13.5px;
    }

    body.light .nav a{
      background: rgba(255,255,255,0.65);
    }

    .nav a:hover{
      transform: translateX(2px);
      background: rgba(56,189,248,0.10);
    }

    .searchbox{
      margin-top: 12px;
      padding: 12px;
      border-radius: 18px;
      border: 1px solid var(--border);
      background: rgba(255,255,255,0.04);
    }

    .searchbox label{
      font-size: 12.5px;
      color: var(--muted);
      font-weight: 800;
      display:block;
      margin-bottom: 8px;
    }

    .searchbox input{
      width:100%;
      padding: 10px 12px;
      border-radius: 14px;
      border: 1px solid rgba(255,255,255,0.10);
      background: rgba(15,23,42,0.45);
      color: var(--text);
      outline:none;
      font-weight: 700;
    }

    body.light .searchbox input{
      background: rgba(255,255,255,0.75);
      color:#0f172a;
    }

    /* Main */
    .main{
      padding: 26px 18px 40px;
      max-width: 1200px;
      margin: 0 auto;
      width: 100%;
    }

    .hero{
      padding: 22px 22px;
      border-radius: var(--radius);
      background: linear-gradient(135deg, rgba(56,189,248,0.14), rgba(167,139,250,0.10));
      border: 1px solid var(--border);
      box-shadow: var(--shadow);
      position: relative;
      overflow: hidden;
      backdrop-filter: var(--glass);
    }

    .hero h2{
      font-size: 28px;
      font-weight: 900;
      letter-spacing: 0.2px;
    }

    .hero p{
      margin-top: 10px;
      color: var(--muted);
      line-height: 1.75;
      font-size: 15px;
      max-width: 980px;
    }

    .tagrow{
      margin-top: 14px;
      display:flex;
      flex-wrap: wrap;
      gap:10px;
    }

    .tag{
      padding: 8px 12px;
      border-radius: 999px;
      border: 1px solid rgba(255,255,255,0.12);
      background: rgba(15,23,42,0.40);
      backdrop-filter: var(--glass);
      font-size: 13px;
      color: var(--text);
      display:flex;
      align-items:center;
      gap:8px;
      font-weight: 800;
    }
    body.light .tag{background: rgba(255,255,255,0.65);}

    .dot{
      width:10px; height:10px;
      border-radius:50%;
      background: var(--accent);
      box-shadow: 0 0 12px rgba(56,189,248,0.6);
    }

    /* Tabs */
    .tabs{
      margin-top: 14px;
      border-radius: var(--radius);
      border: 1px solid var(--border);
      background: rgba(255,255,255,0.04);
      box-shadow: var(--shadow);
      overflow:hidden;
      backdrop-filter: var(--glass);
    }

    .tab-buttons{
      display:flex;
      flex-wrap: wrap;
      gap:8px;
      padding: 12px;
      border-bottom: 1px solid rgba(255,255,255,0.08);
      background: rgba(255,255,255,0.02);
    }

    .tab-btn{
      cursor:pointer;
      border:none;
      padding: 10px 12px;
      border-radius: 14px;
      font-weight: 900;
      color: var(--text);
      background: rgba(255,255,255,0.06);
      border: 1px solid rgba(255,255,255,0.10);
      transition: 0.2s ease;
    }

    .tab-btn.active{
      background: linear-gradient(135deg, rgba(56,189,248,0.18), rgba(167,139,250,0.16));
      border: 1px solid rgba(56,189,248,0.35);
      box-shadow: 0 0 0 3px rgba(56,189,248,0.10) inset;
    }

    .tab-content{
      padding: 16px;
    }

    /* Cards */
    .grid{
      display:grid;
      grid-template-columns: repeat(12, 1fr);
      gap: 14px;
    }

    .card{
      grid-column: span 12;
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 16px 16px;
      box-shadow: var(--shadow);
      backdrop-filter: var(--glass);
    }

    @media(min-width: 900px){
      .card.half{grid-column: span 6;}
      .card.two-thirds{grid-column: span 8;}
      .card.one-third{grid-column: span 4;}
    }

    .card h3{
      font-size: 17px;
      font-weight: 900;
      display:flex;
      align-items:center;
      gap:10px;
      margin-bottom: 8px;
    }

    .pill{
      font-size: 12px;
      padding: 5px 10px;
      border-radius: 999px;
      border: 1px solid rgba(255,255,255,0.12);
      background: rgba(56,189,248,0.12);
      color: #dbeafe;
      font-weight: 900;
    }
    body.light .pill{color:#0f172a;}

    .card p{
      color: var(--muted);
      line-height: 1.75;
      font-size: 14.6px;
      margin-bottom: 10px;
    }

    .list{
      display:flex;
      flex-direction: column;
      gap:10px;
      margin-top: 10px;
    }

    .item{
      padding: 12px 12px;
      border-radius: 16px;
      background: rgba(15,23,42,0.45);
      border: 1px solid rgba(255,255,255,0.08);
      color: var(--muted);
      font-size: 14px;
      line-height: 1.6;
    }
    body.light .item{background: rgba(255,255,255,0.65);}

    .item strong{color: var(--text);}

    .callout{
      margin-top: 12px;
      padding: 12px 14px;
      border-radius: 18px;
      border: 1px solid rgba(34,197,94,0.25);
      background: rgba(34,197,94,0.10);
      color: #bbf7d0;
      font-size: 14px;
      line-height: 1.6;
      font-weight: 700;
    }
    body.light .callout{color:#0f172a;}

    .callout.warn{
      border: 1px solid rgba(245,158,11,0.30);
      background: rgba(245,158,11,0.10);
      color: #fde68a;
    }
    body.light .callout.warn{color:#0f172a;}

    .callout.bad{
      border: 1px solid rgba(239,68,68,0.35);
      background: rgba(239,68,68,0.10);
      color: #fecaca;
    }
    body.light .callout.bad{color:#0f172a;}

    /* Code */
    .code-wrap{
      margin-top: 10px;
      border-radius: 18px;
      overflow:hidden;
      border: 1px solid rgba(255,255,255,0.10);
      background: var(--codebg);
    }

    .code-topbar{
      display:flex;
      justify-content: space-between;
      align-items:center;
      gap: 10px;
      padding: 10px 12px;
      background: rgba(255,255,255,0.04);
      border-bottom: 1px solid rgba(255,255,255,0.08);
      font-size: 13px;
      color: var(--muted);
    }

    .mini-actions{
      display:flex;
      gap:8px;
      flex-wrap: wrap;
    }

    .mini-btn{
      cursor:pointer;
      border:none;
      padding: 8px 10px;
      border-radius: 12px;
      font-weight: 900;
      background: rgba(255,255,255,0.08);
      color: var(--text);
      border: 1px solid rgba(255,255,255,0.10);
    }

    pre{
      margin:0;
      padding: 16px 16px 18px;
      overflow:auto;
      font-size: 13.2px;
      line-height: 1.6;
      color: #e2e8f0;
      white-space: pre;
      font-family: Consolas, "Courier New", monospace;
    }

    /* Output */
    .output{
      margin-top: 10px;
      border-radius: 18px;
      border: 1px solid rgba(255,255,255,0.10);
      background: rgba(15,23,42,0.50);
      padding: 14px;
      font-family: Consolas, monospace;
      font-size: 13px;
      color: #e2e8f0;
      overflow:auto;
      max-height: 320px;
      line-height: 1.6;
    }
    body.light .output{
      background: rgba(255,255,255,0.75);
      color:#0f172a;
    }

    /* Accordion */
    details{
      border: 1px solid rgba(255,255,255,0.10);
      border-radius: 18px;
      background: rgba(255,255,255,0.04);
      overflow:hidden;
      margin-top: 10px;
    }
    details summary{
      cursor:pointer;
      padding: 12px 14px;
      font-weight: 900;
      color: var(--text);
      list-style:none;
      user-select:none;
      display:flex;
      align-items:center;
      justify-content: space-between;
      gap: 10px;
    }
    details summary::-webkit-details-marker{display:none;}
    details .inside{
      padding: 0 14px 14px;
      color: var(--muted);
      line-height: 1.7;
      font-size: 14.4px;
    }

    .kbd{
      display:inline-block;
      padding: 2px 8px;
      border-radius: 10px;
      border: 1px solid rgba(255,255,255,0.12);
      background: rgba(255,255,255,0.06);
      color: var(--text);
      font-weight: 900;
      font-size: 12px;
    }

    mark{
      background: rgba(56,189,248,0.20);
      color: var(--text);
      padding: 0 4px;
      border-radius: 6px;
    }

    .footer{
      margin-top: 14px;
      text-align:center;
      color: rgba(148,163,184,0.85);
      font-size: 13px;
      line-height: 1.6;
      padding-bottom: 16px;
    }
  </style>
</head>

<body>
  <div class="layout">

    <!-- SIDEBAR -->
    <aside class="sidebar">
      <div class="brand">
        <h1>NumPy ULTRA PRO</h1>
        <p>Portfolio + Deep Explanation + Code + Fixes + Search 🔥</p>

        <button class="btn secondary" onclick="toggleTheme()">🌙 / ☀️ Theme</button>
        <button class="btn secondary" onclick="downloadPy()">📥 Download .py File</button>
      </div>

      <div class="searchbox">
        <label>🔍 Search in this page</label>
        <input id="searchInput" placeholder="Try: outliers, mask, cumprod, diff, clip..." oninput="runSearch()"/>
      </div>

      <div class="nav">
        <a href="#top">🏠 Home</a>
        <a href="#tabExplain">📘 Explanation</a>
        <a href="#tabCode">💻 Code</a>
        <a href="#tabOutput">📌 Output Preview</a>
        <a href="#tabFixes">🛠️ Fixes / Mistakes</a>
      </div>

      <div class="callout warn" style="margin-top:12px;">
        ⚠️ IMPORTANT: This HTML is for viewing in browser only.<br/>
        Python code must run in a <b>.py</b> file, not inside HTML output.
      </div>
    </aside>

    <!-- MAIN -->
    <main class="main" id="top">

      <section class="hero">
        <h2>NumPy Mini Projects (ULTRA PRO Edition)</h2>
        <p id="searchArea">
          This is a premium portfolio-style HTML page that explains your NumPy script in deep detail.
          It includes your full Python code, output preview, and fixes for common mistakes like:
          <b>“Why HTML shows in output?”</b> and <b>“Where is my Python code?”</b>
        </p>

        <div class="tagrow">
          <div class="tag"><span class="dot"></span> Project 1: Outliers + Normalize</div>
          <div class="tag"><span class="dot"></span> Project 2: Stock Simulation</div>
          <div class="tag"><span class="dot"></span> Project 3: Image Matrix</div>
        </div>
      </section>

      <!-- Tabs -->
      <section class="tabs" style="margin-top:14px;">
        <div class="tab-buttons">
          <button class="tab-btn active" id="tabExplain" onclick="openTab('explain')">📘 Explanation</button>
          <button class="tab-btn" id="tabCode" onclick="openTab('code')">💻 Code</button>
          <button class="tab-btn" id="tabOutput" onclick="openTab('output')">📌 Output</button>
          <button class="tab-btn" id="tabFixes" onclick="openTab('fixes')">🛠️ Fixes</button>
        </div>

        <div class="tab-content">

          <!-- EXPLANATION TAB -->
          <div class="tab-panel" id="panel-explain">
            <div class="grid">

              <div class="card half">
                <h3>Project 1: Numerical Data Analysis Engine <span class="pill">Masking + Normalize</span></h3>
                <p>
                  This project generates random data, inserts outliers, removes them using
                  <b>Boolean masking</b>, and finally scales the data to <b>0 → 1</b>.
                </p>

                <div class="list">
                  <div class="item"><strong>Step 1:</strong> Create 50 values using normal distribution around 25.</div>
                  <div class="item"><strong>Step 2:</strong> Insert two extreme outliers: 85 and -15.</div>
                  <div class="item"><strong>Step 3:</strong> Compute mean, median, and standard deviation.</div>
                  <div class="item"><strong>Step 4:</strong> Remove values outside <mark>mean ± 2×std</mark>.</div>
                  <div class="item"><strong>Step 5:</strong> Normalize remaining values into range 0 to 1.</div>
                </div>

                <details>
                  <summary>📌 Why mean ± 2×std? <span>➕</span></summary>
                  <div class="inside">
                    In a normal distribution, most values fall inside about <b>2 standard deviations</b>
                    from the mean. Anything far outside can be considered an outlier.
                    This is a simple but powerful cleaning method.
                  </div>
                </details>

                <div class="callout">
                  ✅ Best part: Masking avoids loops and works super fast on big arrays.
                </div>
              </div>

              <div class="card half">
                <h3>Project 2: Stock Price Analysis & Simulation <span class="pill">cumprod + volatility</span></h3>
                <p>
                  This project simulates stock prices using random daily returns and predicts
                  future possible prices using multiple simulation paths.
                </p>

                <div class="list">
                  <div class="item">
                    <strong>Daily Returns:</strong> small random % change each day.
                  </div>
                  <div class="item">
                    <strong>Price Series:</strong> created using <mark>np.cumprod</mark> to apply compound growth.
                  </div>
                  <div class="item">
                    <strong>Volatility:</strong> standard deviation of returns = risk level.
                  </div>
                  <div class="item">
                    <strong>Simulated Paths:</strong> 5 future paths, each for 10 days.
                  </div>
                </div>

                <details>
                  <summary>📌 What does np.cumprod do? <span>➕</span></summary>
                  <div class="inside">
                    <b>cumprod</b> means cumulative product. It multiplies values step-by-step:
                    <br/><br/>
                    Day1: 100 × (1+r1) <br/>
                    Day2: Day1 × (1+r2) <br/>
                    Day3: Day2 × (1+r3) ... <br/><br/>
                    This is how real stock prices grow or fall over time.
                  </div>
                </details>

                <div class="callout warn">
                  ⚠️ Real stock markets are more complex, but this is a great learning simulation.
                </div>
              </div>

              <div class="card two-thirds">
                <h3>Project 3: Image Processing with NumPy <span class="pill">clip + diff + invert</span></h3>
                <p>
                  Here, an image is treated like a matrix of pixel values. You draw shapes using slicing,
                  brighten using clipping, invert colors, and detect edges using differences.
                </p>

                <div class="list">
                  <div class="item">
                    <strong>Blank image:</strong> <mark>np.zeros((10,10))</mark> creates black pixels.
                  </div>
                  <div class="item">
                    <strong>Gray square:</strong> <mark>image[2:8,2:8]=150</mark> fills the center.
                  </div>
                  <div class="item">
                    <strong>White center:</strong> <mark>image[4:6,4:6]=255</mark>.
                  </div>
                  <div class="item">
                    <strong>Brightness:</strong> <mark>np.clip(image+50,0,255)</mark> prevents overflow.
                  </div>
                  <div class="item">
                    <strong>Edge detection:</strong> <mark>np.diff(image, axis=0/1)</mark>.
                  </div>
                </div>

                <details>
                  <summary>📌 Why np.clip is important? <span>➕</span></summary>
                  <div class="inside">
                    Pixel values must stay inside <b>0 to 255</b>. If you add brightness without clip,
                    values can go above 255 and become invalid. Clip keeps them safe.
                  </div>
                </details>

                <div class="callout">
                  ✅ This is exactly how Computer Vision starts: treat images as arrays and apply math.
                </div>
              </div>

              <div class="card one-third">
                <h3>Quick Commands <span class="pill">Run Correctly</span></h3>
                <p>
                  To run the Python script correctly, do this:
                </p>
                <div class="list">
                  <div class="item"><strong>1)</strong> Save code as: <b>numpy_projects.py</b></div>
                  <div class="item"><strong>2)</strong> Run in terminal: <span class="kbd">python numpy_projects.py</span></div>
                  <div class="item"><strong>3)</strong> Output appears in terminal/console</div>
                </div>

                <div class="callout warn">
                  ⚠️ Don’t run HTML as Python. Browser runs HTML, not Python.
                </div>
              </div>

            </div>
          </div>

          <!-- CODE TAB -->
          <div class="tab-panel" id="panel-code" style="display:none;">
            <div class="card">
              <h3>Full Python Code (Your Script) <span class="pill">Copy + Download</span></h3>
              <p>
                This is your exact code. You can copy it or download it as a <b>.py</b> file.
              </p>

              <div class="code-wrap">
                <div class="code-topbar">
                  <div>numpy_projects.py</div>
                  <div class="mini-actions">
                    <button class="mini-btn" onclick="copyText('codeBlock')">📋 Copy</button>
                    <button class="mini-btn" onclick="downloadPy()">📥 Download</button>
                  </div>
                </div>

                <pre id="codeBlock">import numpy as np

def run_data_analysis_engine():
    print("<<< Project 1: Numerical Data Analysis Engine >>>")

    data = np.random.normal(loc=25, scale=5, size=50)

    data[10] = 85.0
    data[25] = -15.0

    print(f"Original Data (first 10): {data[:10]}")

    mean_val = np.mean(data)
    median_val = np.median(data)
    std_dev = np.std(data)

    lower_bound = mean_val - 2 * std_dev
    upper_bound = mean_val + 2 * std_dev

    mask = (data >= lower_bound) & (data <= upper_bound)
    filtered_data = data[mask]

    d_min, d_max = filtered_data.min(), filtered_data.max()
    normalized_data = (filtered_data - d_min) / (d_max - d_min)

    print(f"Mean: {mean_val:.2f}")
    print(f"Outliers removed: {len(data) - len(filtered_data)}")
    print(f"Normalized range: {normalized_data.min():.1f} to {normalized_data.max():.1f}")
    print("Insight: Masking allows us to clean data instantly without loops.\n")

def run_stock_analysis():
    print("<<< Project 2: Stock Price Analysis & Simulation >>>")

    daily_returns = np.random.normal(0.001, 0.02, 100)
    price_series = 100 * np.cumprod(1 + daily_returns)

    changes = np.diff(price_series) / price_series[:-1]

    moving_avg = np.array([np.mean(price_series[i:i+5]) for i in range(len(price_series)-5)])

    last_price = price_series[-1]
    volatility = np.std(daily_returns)

    simulated_returns = np.random.normal(0.001, volatility, (5, 10))
    simulated_prices = last_price * np.cumprod(1 + simulated_returns, axis=1)

    print(f"Current Stock Price: ${last_price:.2f}")
    print(f"Historical Volatility: {volatility:.4f}")
    print(f"Simulated price in 10 days (5 paths): {simulated_prices[:, -1]}")
    print("Insight: Random simulations help us visualize potential risk.\n")

def run_image_processing():
    print("<<< Project 3: Image Processing with NumPy >>>")

    image = np.zeros((10, 10))
    image[2:8, 2:8] = 150  # Draw a gray square in the middle
    image[4:6, 4:6] = 255  # Draw a white center

    print("Original Image Array (Center 4x4):")
    print(image[3:7, 3:7])

    brighter_image = np.clip(image + 50, 0, 255)

    inverted_image = 255 - image

    vertical_edges = np.diff(image, axis=0)
    horizontal_edges = np.diff(image, axis=1)
    img_norm = image / 255.0

    print("\nInverted Image (Center 4x4):")
    print(inverted_image[3:7, 3:7])
    print("\nVertical Edge Detection (Row differences):")
    print(vertical_edges[1:4, 1:4])
    print("\nInsight: In NumPy, an image is just a matrix. Filters are just math on that matrix.")


# Main Execution
if __name__ == "__main__":
    run_data_analysis_engine()
    run_stock_analysis()
    run_image_processing()</pre>
              </div>

              <div class="callout">
                ✅ Your code is correct. No syntax errors. You just need to run it in Python, not in HTML.
              </div>
            </div>
          </div>

          <!-- OUTPUT TAB -->
          <div class="tab-panel" id="panel-output" style="display:none;">
            <div class="grid">
              <div class="card two-thirds">
                <h3>Console Output Preview <span class="pill">Random Each Run</span></h3>
                <p>
                  Because you use random numbers, output changes every time. If you want same output,
                  add: <mark>np.random.seed(42)</mark> at the top.
                </p>

                <div class="output">
<<< Project 1: Numerical Data Analysis Engine >>>
Original Data (first 10): [ ... random values ... ]
Mean: 25.xx
Outliers removed: 2
Normalized range: 0.0 to 1.0

<<< Project 2: Stock Price Analysis & Simulation >>>
Current Stock Price: $xxx.xx
Historical Volatility: 0.0xxx
Simulated price in 10 days (5 paths): [ ... 5 values ... ]

<<< Project 3: Image Processing with NumPy >>>
Original Image Array (Center 4x4):
[[150. 150. 150. 150.]
 [150. 255. 255. 150.]
 [150. 255. 255. 150.]
 [150. 150. 150. 150.]]
                </div>

                <div class="callout warn">
                  ⚠️ If you open HTML in browser, it will show HTML UI only. Python output will NOT run inside browser.
                </div>
              </div>

              <div class="card one-third">
                <h3>Make Output Look Beautiful <span class="pill">Extra Upgrade</span></h3>
                <p>
                  Want output to look more beautiful? Run Python in terminal and format using:
                </p>
                <div class="list">
                  <div class="item"><strong>Option 1:</strong> Use pandas DataFrame for tables</div>
                  <div class="item"><strong>Option 2:</strong> Use matplotlib for graphs</div>
                  <div class="item"><strong>Option 3:</strong> Use rich library for colored terminal output</div>
                </div>
                <div class="callout">
                  ✅ If you say “YES”, I will upgrade your Python output into graphs + tables too.
                </div>
              </div>
            </div>
          </div>

          <!-- FIXES TAB -->
          <div class="tab-panel" id="panel-fixes" style="display:none;">
            <div class="grid">
              <div class="card half">
                <h3>Why HTML is showing in Output? <span class="pill">Your Issue</span></h3>
                <p>
                  Because you are mixing file types. If you run an HTML file, the browser will display HTML,
                  not run Python.
                </p>

                <div class="callout bad">
                  ❌ Browser cannot execute Python code directly.
                </div>

                <div class="list">
                  <div class="item"><strong>Correct:</strong> Save Python code in <b>.py</b> file and run with Python.</div>
                  <div class="item"><strong>Correct:</strong> Save HTML in <b>.html</b> file and open in browser.</div>
                  <div class="item"><strong>Wrong:</strong> Put Python inside HTML and expect it to run automatically.</div>
                </div>
              </div>

              <div class="card half">
                <h3>Where is my Python code? <span class="pill">Fixed</span></h3>
                <p>
                  Your Python code is inside the HTML under the <b>Code Tab</b>.  
                  Click <b>💻 Code</b> tab or press:
                  <span class="kbd">Ctrl</span> + <span class="kbd">F</span> and search <mark>import numpy</mark>.
                </p>

                <div class="callout">
                  ✅ Your Python code is safe and included in this file.
                </div>
              </div>

              <div class="card">
                <h3>Best Setup (Recommended) <span class="pill">Professional</span></h3>
                <div class="list">
                  <div class="item"><strong>1)</strong> Keep HTML file only for explanation: <b>numpy_ultra_pro.html</b></div>
                  <div class="item"><strong>2)</strong> Keep Python file only for running code: <b>numpy_projects.py</b></div>
                  <div class="item"><strong>3)</strong> Run python file in terminal: <span class="kbd">python numpy_projects.py</span></div>
                </div>

                <div class="callout warn">
                  ⚠️ If you want to run Python in browser, you need special tools like PyScript or Brython.
                  (Tell me and I will make that version too.)
                </div>
              </div>
            </div>
          </div>

        </div>
      </section>

      <div class="footer">
        ULTRA PRO HTML Portfolio ✨ | Made to look beautiful for viewers + Kaggle portfolio style.
      </div>

    </main>
  </div>

  <script>
    // Theme toggle
    function toggleTheme(){
      document.body.classList.toggle("light");
      localStorage.setItem("theme", document.body.classList.contains("light") ? "light" : "dark");
    }

    // Load saved theme
    (function(){
      const saved = localStorage.getItem("theme");
      if(saved === "light"){
        document.body.classList.add("light");
      }
    })();

    // Tabs
    function openTab(name){
      const panels = ["explain","code","output","fixes"];
      panels.forEach(p=>{
        document.getElementById("panel-"+p).style.display = (p===name) ? "block" : "none";
      });

      document.querySelectorAll(".tab-btn").forEach(btn=>btn.classList.remove("active"));
      const btnMap = {
        explain:"tabExplain",
        code:"tabCode",
        output:"tabOutput",
        fixes:"tabFixes"
      };
      document.getElementById(btnMap[name]).classList.add("active");
    }

    // Copy any element text
    function copyText(id){
      const text = document.getElementById(id).innerText;
      navigator.clipboard.writeText(text).then(()=>{
        alert("✅ Copied successfully!");
      });
    }

    // Download .py file
    function downloadPy(){
      const code = document.getElementById("codeBlock").innerText;
      const blob = new Blob([code], {type: "text/plain"});
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "numpy_projects.py";
      document.body.appendChild(a);
      a.click();
      a.remove();
    }

    // Search highlight
    function runSearch(){
      const q = document.getElementById("searchInput").value.trim().toLowerCase();
      const area = document.getElementById("searchArea");

      // Reset highlights by reloading original hero paragraph text (simple approach)
      area.innerHTML = `This is a premium portfolio-style HTML page that explains your NumPy script in deep detail.
          It includes your full Python code, output preview, and fixes for common mistakes like:
          <b>“Why HTML shows in output?”</b> and <b>“Where is my Python code?”</b>`;

      if(!q) return;

      // Highlight only inside hero paragraph for simplicity
      const raw = area.innerHTML;
      const regex = new RegExp(q, "gi");
      area.innerHTML = raw.replace(regex, (m)=>`<mark>${m}</mark>`);
    }
  </script>
</body>
</html>
