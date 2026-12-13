import xml.etree.ElementTree as ET
import urllib.parse
import zlib
import struct
import subprocess
import os

drawio_path = "/Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week2_architecture_v1.drawio"
png_path = "/Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week2_architecture_v1.png"
temp_html = "/Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/temp_render_v1.html"

# 1. Parse and verify ElementTree on drawio
try:
    tree = ET.parse(drawio_path)
    root = tree.getroot()
    ver = root.get("version", "unknown")
    print("Draw.io XML successfully parsed! Version: " + str(ver))
except Exception as e:
    print("XML Parse Failure: " + str(e))
    exit(1)

cells = root.findall(".//mxCell")
print("Total mxCell elements: " + str(len(cells)))

# 2. Render HTML for headless Chrome screenshot
html_content = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
  body { margin: 0; padding: 25px; background: #ffffff; width: 1654px; height: 860px; overflow: hidden; }
  .canvas { position: relative; width: 1604px; height: 810px; }
  .box { position: absolute; border-radius: 8px; padding: 14px 18px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
  .title { font-weight: 700; font-size: 14px; margin-bottom: 6px; }
  .divider { border: 0; border-top: 1px solid rgba(0,0,0,0.1); margin: 6px 0 10px 0; }
  .content { font-size: 11px; line-height: 1.5; }
  
  .c-blue { background: #f0f9ff; border: 2px solid #0284c7; color: #0369a1; }
  .c-amber { background: #fef3c7; border: 2px solid #d97706; color: #92400e; }
  .c-purple { background: #f5f3ff; border: 2px solid #7c3aed; color: #5b21b6; }
  .c-emerald { background: #ecfdf5; border: 2px solid #059669; color: #065f46; }
  .c-slate { background: #ffffff; border: 2px solid #334155; color: #0f172a; }
  .c-orange { background: #ffedd5; border: 2px solid #ea580c; color: #9a3412; }
  .c-legend { background: #ffffff; border: 1px solid #94a3b8; color: #475569; }
  
  .sub-box { border-radius: 6px; padding: 9px 13px; margin-bottom: 10px; font-size: 10.5px; line-height: 1.45; }
  .s-blue { background: #eff6ff; border: 1.5px solid #3b82f6; color: #1e40af; }
  .s-rose { background: #ffe4e6; border: 1.5px solid #e11d48; color: #9f1239; }
  .s-purple { background: #f3e8ff; border: 1.5px solid #9333ea; color: #6b21a8; }
  .s-teal { background: #ccfbf1; border: 1.5px solid #0d9488; color: #115e59; }
  .s-slate { background: #f1f5f9; border: 1.5px solid #64748b; color: #1e293b; }

  svg.connectors { position: absolute; top: 0; left: 0; width: 1604px; height: 810px; pointer-events: none; z-index: 10; }
  .conn-badge { position: absolute; background: #ffffff; border-radius: 12px; padding: 2px 9px; font-size: 9.5px; font-weight: 700; box-shadow: 0 1px 3px rgba(0,0,0,0.15); z-index: 20; border: 1px solid #cbd5e1; }
</style>
</head>
<body>
<div class="canvas">
  <svg class="connectors">
    <defs>
      <marker id="arrow-blue" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 8 5 L 0 9 z" fill="#0284c7" /></marker>
      <marker id="arrow-amber" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 8 5 L 0 9 z" fill="#d97706" /></marker>
      <marker id="arrow-emerald" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 8 5 L 0 9 z" fill="#059669" /></marker>
      <marker id="arrow-indigo" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 8 5 L 0 9 z" fill="#2563eb" /></marker>
      <marker id="arrow-orange" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 8 5 L 0 9 z" fill="#ea580c" /></marker>
      <marker id="arrow-slate" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 8 5 L 0 9 z" fill="#0f172a" /></marker>
    </defs>
    <!-- 1: User to App -->
    <path d="M 260 180 L 285 180" fill="none" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arrow-blue)" />
    <!-- 2: App to Guardrail -->
    <path d="M 420 205 L 420 185" fill="none" stroke="#d97706" stroke-width="2" marker-end="url(#arrow-amber)" />
    <!-- 3: KB to AI Core -->
    <path d="M 885 185 L 885 205" fill="none" stroke="#059669" stroke-width="2.5" marker-end="url(#arrow-emerald)" />
    <!-- 4: App to AI Core -->
    <path d="M 555 490 L 580 490" fill="none" stroke="#2563eb" stroke-width="2.5" marker-end="url(#arrow-indigo)" />
    <!-- 5: AI Core to Eval Monitoring -->
    <path d="M 1190 230 L 1215 230" fill="none" stroke="#ea580c" stroke-width="2" stroke-dasharray="5,4" marker-end="url(#arrow-orange)" />
    <!-- 6: AI Core to Response Output -->
    <path d="M 1190 510 L 1215 510" fill="none" stroke="#0f172a" stroke-width="2.5" marker-end="url(#arrow-slate)" />
  </svg>

  <!-- Flow Badges -->
  <div class="conn-badge" style="left: 232px; top: 168px; color: #0284c7; border-color: #0284c7;">1. Concept & Stack</div>
  <div class="conn-badge" style="left: 350px; top: 190px; color: #d97706; border-color: #d97706;">2. Scope Check</div>
  <div class="conn-badge" style="left: 810px; top: 190px; color: #059669; border-color: #059669;">3. Briefs & Rubrics</div>
  <div class="conn-badge" style="left: 520px; top: 477px; color: #2563eb; border-color: #2563eb;">4. Run Pipeline</div>
  <div class="conn-badge" style="left: 1145px; top: 218px; color: #ea580c; border-color: #ea580c;">5. Quality Audit</div>
  <div class="conn-badge" style="left: 1145px; top: 498px; color: #0f172a; border-color: #0f172a;">6. Assessment Output</div>

  <!-- User Box -->
  <div class="box c-blue" style="left: 0px; top: 0px; width: 260px; height: 360px;">
    <div class="title">User / Hackathon Team</div>
    <div class="divider"></div>
    <div class="content">
      • Hackathon Participants<br>
      • Student Developers & Designers<br><br>
      <b>Submits (FR1):</b><br>
      - Candidate Project Concept<br>
      - Target Problem Statement & Track<br>
      - Declared Tech Stack & Skill Sets<br>
      - Available 24–48h Time Budget<br>
      - Initial Architectural Assumptions
    </div>
  </div>

  <!-- Legend Box -->
  <div class="box c-legend" style="left: 0px; top: 380px; width: 260px; height: 400px;">
    <div class="title" style="font-size: 12.5px;">Legend & Architecture Conventions</div>
    <div class="divider"></div>
    <div class="content" style="font-size: 10.5px; line-height: 1.6;">
      <div style="margin-bottom: 6px;"><span style="display:inline-block;width:12px;height:12px;background:#f0f9ff;border:1.5px solid #0284c7;vertical-align:middle;margin-right:6px;border-radius:2px;"></span><b>User Layer</b> (Inputs & Intent)</div>
      <div style="margin-bottom: 6px;"><span style="display:inline-block;width:12px;height:12px;background:#fef3c7;border:1.5px solid #d97706;vertical-align:middle;margin-right:6px;border-radius:2px;"></span><b>Guardrail</b> (Scope & Safety)</div>
      <div style="margin-bottom: 6px;"><span style="display:inline-block;width:12px;height:12px;background:#f5f3ff;border:1.5px solid #7c3aed;vertical-align:middle;margin-right:6px;border-radius:2px;"></span><b>Workbench</b> (Interactive UI & CLI)</div>
      <div style="margin-bottom: 6px;"><span style="display:inline-block;width:12px;height:12px;background:#ecfdf5;border:1.5px solid #059669;vertical-align:middle;margin-right:6px;border-radius:2px;"></span><b>Domain RAG</b> (Official PDFs)</div>
      <div style="margin-bottom: 6px;"><span style="display:inline-block;width:12px;height:12px;background:#ffffff;border:1.5px solid #2563eb;vertical-align:middle;margin-right:6px;border-radius:2px;"></span><b>AI Core</b> (5 Sub-Engines)</div>
      <div style="margin-bottom: 6px;"><span style="display:inline-block;width:12px;height:12px;background:#ffedd5;border:1.5px solid #ea580c;vertical-align:middle;margin-right:6px;border-radius:2px;"></span><b>Telemetry & Audit</b> (Metrics Point)</div>
      <div style="margin-bottom: 8px;"><span style="display:inline-block;width:12px;height:12px;background:#ffffff;border:1.5px solid #334155;vertical-align:middle;margin-right:6px;border-radius:2px;"></span><b>Structured Output</b> (MVP & Scorecard)</div>
      <hr style="border:0;border-top:1px dashed #cbd5e1;margin:8px 0;">
      <div><b>Solid Line:</b> Primary Execution Flow</div>
      <div><b>Dashed Line:</b> Telemetry & Audit Stream</div>
    </div>
  </div>

  <!-- Guardrail Box -->
  <div class="box c-amber" style="left: 285px; top: 0px; width: 270px; height: 185px;">
    <div class="title">Scope & Safety Guardrail</div>
    <div class="divider"></div>
    <div class="content">
      <b>Controls (FR6, RAI2, RAI3):</b><br>
      • 4-Tier Boundary Check:<br>
      &nbsp;&nbsp;1. Harmful requests (exploits / malware)<br>
      &nbsp;&nbsp;2. Unauthorized competition manipulation<br>
      &nbsp;&nbsp;3. Plagiarism & dishonest practices<br>
      &nbsp;&nbsp;4. Ordinary out-of-scope redirection<br>
      • Client-side credential redactor<br>
      • Zero persistent server-side idea storage<br>
      • Graceful redirect & query refocusing
    </div>
  </div>

  <!-- Workbench Box -->
  <div class="box c-purple" style="left: 285px; top: 205px; width: 270px; height: 575px;">
    <div class="title">Application Interface & Workbench</div>
    <div class="divider"></div>
    <div class="content">
      <b>IdeaMate Workbench:</b><br>
      • Interactive CLI & Web UI Workbench<br>
      • Session State & Context Window Manager<br>
      • Grounded Prompt Template Assembler<br>
      • Structured JSON Output Parser & Exporter<br>
      • Team Scoping History & Versioning<br>
      • Fast Interactive Latency (p90 &lt; 8s)<br>
      • Real-Time Steering & Clarification Loop
    </div>
  </div>

  <!-- Knowledge Sources Box -->
  <div class="box c-emerald" style="left: 580px; top: 0px; width: 610px; height: 185px;">
    <div class="title">Domain Knowledge Sources (RAG Component)</div>
    <div class="divider"></div>
    <div class="content">
      <b>Official Competition Document Ingestion (FR4, NFR2, RAI4):</b><br>
      1. Challenge Problem Statements & Track Briefs (Sponsor Criteria & Goals)<br>
      2. Official Hackathon Event Handbook (Rules, Deadlines, Team Constraints)<br>
      3. Official Judging Rubrics & Guidelines (Novelty, Feasibility, Impact, Alignment)<br>
      • Chunking, Context Retrieval & Exact Page/Section Citation Engine<br>
      • 4-State Detection: Retrieved | Not Found | Ambiguous | Contradicted
    </div>
  </div>

  <!-- AI Capability Core Container -->
  <div class="box" style="left: 580px; top: 205px; width: 610px; height: 575px; border: 2.5px solid #2563eb; background: #ffffff;">
    <div class="title" style="color: #1d4ed8; font-size: 15px; margin-bottom: 12px;">AI Capability Core: Grounded Idea Evaluation & Scoping Engine</div>
    
    <!-- Sub-Engine 1 -->
    <div class="sub-box s-blue">
      <b style="font-size: 12px;">1. Problem Statement Alignment & Competitive Assessor</b><br>
      <b>Role (FR4, FR5):</b><br>
      • Assesses whether idea directly addresses challenge brief, target users, and intended outcomes<br>
      • Uncovers differentiation opportunities against conventional solutions & market apps<br>
      • Identifies competitive strengths, weaknesses, and potential point-loss areas
    </div>

    <!-- Sub-Engine 2 -->
    <div class="sub-box s-rose">
      <b style="font-size: 12px;">2. Technical Feasibility & Dependency Stress-Tester</b><br>
      <b>Role (FR2):</b><br>
      • Cross-references technical complexity with competitive assessment<br>
      • Flags unverified third-party APIs/libraries and impossible training timelines<br>
      • Identifies 24–48h implementation bottlenecks calibrated to declared team skill sets
    </div>

    <!-- Sub-Engine 3 -->
    <div class="sub-box s-purple">
      <b style="font-size: 12px;">3. MVP Scoping & Feature Prioritizer</b><br>
      <b>Role (FR3):</b><br>
      • Classifies features into demo-critical Must-Haves, optional Nice-to-Haves, and explicit Cut List<br>
      • Prioritizes Must-Haves maximizing judging value within realistic 24–48h sprint window<br>
      • Eliminates enterprise over-engineering and unbuildable multi-platform bloat
    </div>

    <!-- Sub-Engine 4 -->
    <div class="sub-box s-teal">
      <b style="font-size: 12px;">4. Rubric Evaluator & Output Schema Enforcer</b><br>
      <b>Role (FR5, NFR4, Section 1.1):</b><br>
      • Audits scope against Novelty, Technical Execution, Impact, and Track Alignment<br>
      • Computes criterion-level scores with supporting evidence and diagnostic rationales<br>
      • Assigns overall qualitative rating: Strong, Moderate, or Weak (no win prediction)
    </div>

    <!-- Sub-Engine 5 -->
    <div class="sub-box s-slate" style="margin-bottom: 0px;">
      <b style="font-size: 12px;">5. Language Model Gateway (Option B Privacy-Conscious API)</b><br>
      • Standardized inference API with structured JSON output enforcement (Pydantic schema)<br>
      • Stateless in-memory execution; client-side credential redaction; zero persistent student IP retention (RAI3)<br>
      • Automatic retries with fallback responses when schema validation repeatedly fails (NFR4)
    </div>
  </div>

  <!-- Evaluation Monitoring Box -->
  <div class="box c-orange" style="left: 1215px; top: 0px; width: 389px; height: 260px;">
    <div class="title">Evaluation & Audit Monitoring Point</div>
    <div class="divider"></div>
    <div class="content">
      <b>System Quality Auditing (NFR1–5, RAI1–4):</b><br>
      • Latency Tracking: Interactive (p90 &lt; 8s), Full Report (p90 &lt; 30s)<br>
      • Standardized Session Cost (&le; $0.05/session, &le; 6k in / 2k out tokens)<br>
      • Citation Presence (100% on rules) & Groundedness (&ge; 90%)<br>
      • Problem Alignment & Rubric Agreement (&ge; 80%, r &ge; 0.70)<br>
      • Feasibility Flaw Recall (&ge; 80%) & Schema Compliance (100%)<br>
      • Counterfactual Tech Stack Fairness Audit (RAI1)
    </div>
  </div>

  <!-- Output Box -->
  <div class="box c-slate" style="left: 1215px; top: 280px; width: 389px; height: 500px;">
    <div class="title">Response: Competitive Assessment & Scoped MVP</div>
    <div class="divider"></div>
    <div class="content">
      <b>Structured JSON Output Contract (Section 1.1):</b><br><br>
      <b>1. Problem Statement Alignment & Differentiation:</b><br>
      &nbsp;&nbsp;- Challenge addressal, unique value proposition, competitive strengths<br><br>
      <b>2. 24–48h Scoped MVP Specification:</b><br>
      &nbsp;&nbsp;- Core Must-Have features (judging-optimized demo critical path)<br>
      &nbsp;&nbsp;- Explicit Cut List & Nice-to-Haves to prevent scope creep<br><br>
      <b>3. Technical Feasibility & Dependency Audit:</b><br>
      &nbsp;&nbsp;- Identified bottlenecks, verified vs. unverified dependencies, risks<br><br>
      <b>4. Rubric Scorecard & Actionable Remediations:</b><br>
      &nbsp;&nbsp;- Dimension scores, supporting evidence, diagnostic point-loss risks<br><br>
      <b>5. Overall Qualitative Assessment:</b><br>
      &nbsp;&nbsp;- Categorized as <b>Strong</b>, <b>Moderate</b>, or <b>Weak</b> (no win prediction)
    </div>
  </div>
</div>
</body>
</html>
"""

with open(temp_html, "w", encoding="utf-8") as f:
    f.write(html_content)

chrome_cmd = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "--headless=new",
    "--disable-gpu",
    "--window-size=1654,860",
    "--device-scale-factor=2",
    f"--screenshot={png_path}",
    temp_html
]
subprocess.run(chrome_cmd, check=True)

# 3. Inject Draw.io mxfile XML into PNG as tEXt chunk
raw_xml = open(drawio_path, "r", encoding="utf-8").read()
encoded_diagram = urllib.parse.quote(raw_xml)

with open(png_path, "rb") as f:
    png_data = f.read()

chunk_type = b"tEXt"
chunk_data = b"mxfile\x00" + encoded_diagram.encode("utf-8")
crc = zlib.crc32(chunk_type + chunk_data) & 0xffffffff
text_chunk = struct.pack(">I", len(chunk_data)) + chunk_type + chunk_data + struct.pack(">I", crc)

# Locate end of IHDR chunk dynamically
ihdr_len = int.from_bytes(png_data[8:12], "big")
ihdr_end = 8 + 4 + 4 + ihdr_len + 4
new_png = png_data[:ihdr_end] + text_chunk + png_data[ihdr_end:]

with open(png_path, "wb") as f:
    f.write(new_png)

if os.path.exists(temp_html):
    os.remove(temp_html)

print("SUCCESS: week2_architecture_v1.png successfully generated with valid embedded Draw.io metadata!")
