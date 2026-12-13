import xml.etree.ElementTree as ET
import urllib.parse
import zlib
import struct
import subprocess
import os

drawio_path = "/Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week3_pipeline_diagram.drawio"
png_path = "/Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week3_pipeline_diagram.png"
temp_html = "/Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/temp_pipeline_render.html"

# 1. Generate clean Draw.io XML without title block
drawio_xml = """<mxfile host="app.diagrams.net" modified="2026-11-22T23:00:00.000Z" agent="Mozilla/5.0" version="21.6.8" type="device">
  <diagram id="ideamate-v1-pipeline" name="IdeaMate V1 Data Pipeline">
    <mxGraphModel dx="1650" dy="950" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1654" pageHeight="650" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />

        <!-- Stage 1: SOURCE -->
        <mxCell id="box_source" value="&lt;b style=&quot;font-size: 13.5px;&quot;&gt;1. SOURCE&lt;/b&gt;&lt;br&gt;&lt;hr&gt;&lt;div style=&quot;text-align: left; font-size: 11px;&quot;&gt;&lt;b&gt;Raw PDF Documents:&lt;/b&gt;&lt;br&gt;• Problem Statements (4 pages, 6.5KB)&lt;br&gt;• Event Handbook (26 pages, 28MB)&lt;br&gt;• Judging Rubrics (5 pages, 109KB)&lt;br&gt;&lt;br&gt;&lt;b&gt;Path:&lt;/b&gt; &lt;code&gt;data/raw/&lt;/code&gt;&lt;br&gt;&lt;b&gt;Format:&lt;/b&gt; Unstructured PDF&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f0f9ff;strokeColor=#0284c7;strokeWidth=2;fontColor=#0369a1;verticalAlign=top;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="40" y="40" width="220" height="230" as="geometry" />
        </mxCell>

        <!-- Stage 2: INGEST -->
        <mxCell id="box_ingest" value="&lt;b style=&quot;font-size: 13.5px;&quot;&gt;2. INGEST&lt;/b&gt;&lt;br&gt;&lt;hr&gt;&lt;div style=&quot;text-align: left; font-size: 11px;&quot;&gt;&lt;b&gt;Source Resolution:&lt;/b&gt;&lt;br&gt;• &lt;code&gt;resolve_source()&lt;/code&gt;&lt;br&gt;• Unambiguous path selection&lt;br&gt;• Existence &amp;amp; permission check&lt;br&gt;&lt;br&gt;&lt;b&gt;Stage Contract:&lt;/b&gt;&lt;br&gt;Source file exists and is readable under &lt;code&gt;RAW_DIR&lt;/code&gt;.&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f5f3ff;strokeColor=#7c3aed;strokeWidth=2;fontColor=#5b21b6;verticalAlign=top;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="300" y="40" width="220" height="230" as="geometry" />
        </mxCell>

        <!-- Stage 3: INSPECT -->
        <mxCell id="box_inspect" value="&lt;b style=&quot;font-size: 13.5px;&quot;&gt;3. INSPECT&lt;/b&gt;&lt;br&gt;&lt;hr&gt;&lt;div style=&quot;text-align: left; font-size: 11px;&quot;&gt;&lt;b&gt;Document Inspection:&lt;/b&gt;&lt;br&gt;• Page count &amp;amp; character validation&lt;br&gt;• Check extractability with &lt;code&gt;pypdf&lt;/code&gt;&lt;br&gt;• Layout &amp;amp; whitespace noise check&lt;br&gt;&lt;br&gt;&lt;b&gt;Contract:&lt;/b&gt; Extractable text &amp;gt; 0&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ecfdf5;strokeColor=#059669;strokeWidth=2;fontColor=#065f46;verticalAlign=top;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="560" y="40" width="230" height="230" as="geometry" />
        </mxCell>

        <!-- Failure Point 1 -->
        <mxCell id="fail_1" value="&lt;b style=&quot;color:#dc2626;&quot;&gt;FAILURE POINT 1: Scanned / Empty PDF&lt;/b&gt;&lt;br&gt;&lt;div style=&quot;text-align: left; font-size: 10.5px;&quot;&gt;&lt;b&gt;Condition:&lt;/b&gt; PDF contains scanned images with 0 extractable text characters.&lt;br&gt;&lt;b&gt;System Response:&lt;/b&gt; Pipeline throws &lt;code&gt;ValueError&lt;/code&gt; with actionable alert: &lt;i&gt;'Scanned PDFs may require OCR.'&lt;/i&gt; Halts immediately.&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fef2f2;strokeColor=#dc2626;strokeWidth=1.5;fontColor=#991b1b;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="560" y="300" width="230" height="130" as="geometry" />
        </mxCell>

        <!-- Stage 4: PREPARE -->
        <mxCell id="box_prepare" value="&lt;b style=&quot;font-size: 13.5px;&quot;&gt;4. PREPARE / TRANSFORM&lt;/b&gt;&lt;br&gt;&lt;hr&gt;&lt;div style=&quot;text-align: left; font-size: 11px;&quot;&gt;&lt;b&gt;Text Normalization &amp;amp; Chunking:&lt;/b&gt;&lt;br&gt;• Whitespace sanitation: &lt;code&gt;re.sub([ \\t]+)&lt;/code&gt;&lt;br&gt;• &lt;b&gt;Paragraph-Aware Splitter&lt;/b&gt; (size=500)&lt;br&gt;• Splits on &lt;code&gt;\\n\\s*\\n&lt;/code&gt; to preserve complete track problem descriptions&lt;br&gt;• Produces 12 coherent chunks (vs 14 fragmented fixed chunks)&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#eff6ff;strokeColor=#2563eb;strokeWidth=2;fontColor=#1d4ed8;verticalAlign=top;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="830" y="40" width="240" height="230" as="geometry" />
        </mxCell>

        <!-- Failure Point 2 -->
        <mxCell id="fail_2" value="&lt;b style=&quot;color:#dc2626;&quot;&gt;FAILURE POINT 2: Chunk Parsing Truncation&lt;/b&gt;&lt;br&gt;&lt;div style=&quot;text-align: left; font-size: 10.5px;&quot;&gt;&lt;b&gt;Condition:&lt;/b&gt; Regex split yields 0 chunks or an empty string chunk.&lt;br&gt;&lt;b&gt;System Response:&lt;/b&gt; Pipeline triggers &lt;code&gt;assert all(row['text'].strip())&lt;/code&gt;, raises &lt;code&gt;ValueError&lt;/code&gt;, and prevents corrupt disk write.&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fef2f2;strokeColor=#dc2626;strokeWidth=1.5;fontColor=#991b1b;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="830" y="300" width="240" height="130" as="geometry" />
        </mxCell>

        <!-- Stage 5: VALIDATE -->
        <mxCell id="box_validate" value="&lt;b style=&quot;font-size: 13.5px;&quot;&gt;5. VALIDATE OUTPUT&lt;/b&gt;&lt;br&gt;&lt;hr&gt;&lt;div style=&quot;text-align: left; font-size: 11px;&quot;&gt;&lt;b&gt;Stage Contract Validation:&lt;/b&gt;&lt;br&gt;• File exists &amp;amp; &lt;code&gt;st_size &amp;gt; 0&lt;/code&gt;&lt;br&gt;• Exported JSONL row count matches in-memory record count (12 chunks)&lt;br&gt;• Output path: &lt;code&gt;data/pipeline_v1/&lt;/code&gt;&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fef3c7;strokeColor=#d97706;strokeWidth=2;fontColor=#92400e;verticalAlign=top;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="1110" y="40" width="230" height="230" as="geometry" />
        </mxCell>

        <!-- Stage 6: RECORD LINEAGE -->
        <mxCell id="box_lineage" value="&lt;b style=&quot;font-size: 13.5px;&quot;&gt;6. RECORD LINEAGE&lt;/b&gt;&lt;br&gt;&lt;hr&gt;&lt;div style=&quot;text-align: left; font-size: 11px;&quot;&gt;&lt;b&gt;Provenance &amp;amp; Repeatability:&lt;/b&gt;&lt;br&gt;• Source SHA-256 fingerprinting&lt;br&gt;• Output SHA-256 fingerprinting&lt;br&gt;• Serializes &lt;code&gt;pipeline_manifest.json&lt;/code&gt;&lt;br&gt;• Repeatability smoke check: Re-runs pipeline &amp;amp; asserts exact hash match&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ecfdf5;strokeColor=#059669;strokeWidth=2;fontColor=#065f46;verticalAlign=top;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="1380" y="40" width="234" height="230" as="geometry" />
        </mxCell>

        <!-- Traceability Callout Box -->
        <mxCell id="trace_box" value="&lt;b style=&quot;font-size: 13px;&quot;&gt;Traceability to Topic 2 Architecture &amp;amp; Requirements&lt;/b&gt;&lt;br&gt;&lt;hr&gt;&lt;div style=&quot;text-align: left; font-size: 11px; line-height: 1.6;&quot;&gt;• &lt;b&gt;Domain Knowledge Component (RAG):&lt;/b&gt; Directly feeds into the Feasibility &amp;amp; Scoping Engine defined in Week 2 V1 Architecture.&lt;br&gt;• &lt;b&gt;FR4 &amp;amp; RAI4 (Verifiable Citations &amp;amp; Transparency):&lt;/b&gt; Every chunk preserves &lt;code&gt;source_sha256&lt;/code&gt; and &lt;code&gt;record_id&lt;/code&gt; to allow exact clause citations in generated scorecards.&lt;br&gt;• &lt;b&gt;NFR2 (Correctness $\\ge 85\\%$):&lt;/b&gt; Paragraph-aware splitting eliminates sentence slicing, guaranteeing high contextual groundedness.&lt;br&gt;• &lt;b&gt;NFR5 (Maintainability):&lt;/b&gt; Batch pipeline re-indexes updated hackathon PDFs in &amp;lt; 2 seconds (exceeding the &amp;lt; 5-minute requirement).&lt;/div&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f8fafc;strokeColor=#334155;strokeWidth=2;fontColor=#0f172a;verticalAlign=top;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="40" y="460" width="1574" height="150" as="geometry" />
        </mxCell>

        <!-- Connectors -->
        <mxCell id="c1" value="" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2.5;strokeColor=#0284c7;" edge="1" source="box_source" target="box_ingest" parent="1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c2" value="" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2.5;strokeColor=#7c3aed;" edge="1" source="box_ingest" target="box_inspect" parent="1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c3" value="" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2.5;strokeColor=#059669;" edge="1" source="box_inspect" target="box_prepare" parent="1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c4" value="" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2.5;strokeColor=#2563eb;" edge="1" source="box_prepare" target="box_validate" parent="1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="c5" value="" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2.5;strokeColor=#d97706;" edge="1" source="box_validate" target="box_lineage" parent="1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Failure connectors -->
        <mxCell id="cf1" value="Text = 0 chars" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=1.5;strokeColor=#dc2626;dashed=1;" edge="1" source="box_inspect" target="fail_1" parent="1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="cf2" value="Empty Chunk" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=1.5;strokeColor=#dc2626;dashed=1;" edge="1" source="box_prepare" target="fail_2" parent="1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""

with open(drawio_path, "w", encoding="utf-8") as f:
    f.write(drawio_xml)

# Validate XML parse
try:
    tree = ET.parse(drawio_path)
    root = tree.getroot()
    print("SUCCESS: week3_pipeline_diagram.drawio parses cleanly into XML ElementTree!")
except Exception as e:
    print("FATAL XML ERROR:", e)
    exit(1)

# 2. Render HTML for headless Chrome screenshot
html_content = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
  body { margin: 0; padding: 25px; background: #ffffff; width: 1654px; height: 650px; overflow: hidden; }
  .canvas { position: relative; width: 1604px; height: 600px; }
  .box { position: absolute; border-radius: 8px; padding: 14px 18px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
  .title { font-weight: 700; font-size: 13.5px; margin-bottom: 6px; }
  .divider { border: 0; border-top: 1px solid rgba(0,0,0,0.1); margin: 6px 0 10px 0; }
  .content { font-size: 11px; line-height: 1.5; }
  
  .c-blue { background: #f0f9ff; border: 2px solid #0284c7; color: #0369a1; }
  .c-purple { background: #f5f3ff; border: 2px solid #7c3aed; color: #5b21b6; }
  .c-emerald { background: #ecfdf5; border: 2px solid #059669; color: #065f46; }
  .c-indigo { background: #eff6ff; border: 2px solid #2563eb; color: #1d4ed8; }
  .c-amber { background: #fef3c7; border: 2px solid #d97706; color: #92400e; }
  .c-lineage { background: #ecfdf5; border: 2px solid #059669; color: #065f46; }
  .c-trace { background: #f8fafc; border: 2px solid #334155; color: #0f172a; }
  .c-fail { background: #fef2f2; border: 1.5px solid #dc2626; color: #991b1b; }

  code { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; background: rgba(0,0,0,0.05); padding: 1px 4px; border-radius: 3px; font-size: 10.5px; }

  svg.connectors { position: absolute; top: 0; left: 0; width: 1604px; height: 600px; pointer-events: none; z-index: 10; }
  .fail-badge { position: absolute; background: #ffffff; border-radius: 10px; padding: 2px 7px; font-size: 9px; font-weight: 700; color: #dc2626; border: 1px solid #dc2626; box-shadow: 0 1px 2px rgba(0,0,0,0.1); z-index: 20; }
</style>
</head>
<body>
<div class="canvas">
  <svg class="connectors">
    <defs>
      <marker id="arrow-blue" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 8 5 L 0 9 z" fill="#0284c7" /></marker>
      <marker id="arrow-purple" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 8 5 L 0 9 z" fill="#7c3aed" /></marker>
      <marker id="arrow-emerald" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 8 5 L 0 9 z" fill="#059669" /></marker>
      <marker id="arrow-indigo" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 8 5 L 0 9 z" fill="#2563eb" /></marker>
      <marker id="arrow-amber" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 8 5 L 0 9 z" fill="#d97706" /></marker>
      <marker id="arrow-red" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 8 5 L 0 9 z" fill="#dc2626" /></marker>
    </defs>
    
    <!-- Stage flow arrows -->
    <path d="M 220 115 L 260 115" fill="none" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arrow-blue)" />
    <path d="M 480 115 L 520 115" fill="none" stroke="#7c3aed" stroke-width="2.5" marker-end="url(#arrow-purple)" />
    <path d="M 750 115 L 790 115" fill="none" stroke="#059669" stroke-width="2.5" marker-end="url(#arrow-emerald)" />
    <path d="M 1030 115 L 1070 115" fill="none" stroke="#2563eb" stroke-width="2.5" marker-end="url(#arrow-indigo)" />
    <path d="M 1300 115 L 1340 115" fill="none" stroke="#d97706" stroke-width="2.5" marker-end="url(#arrow-amber)" />

    <!-- Failure flow arrows -->
    <path d="M 635 230 L 635 260" fill="none" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrow-red)" />
    <path d="M 910 230 L 910 260" fill="none" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrow-red)" />
  </svg>

  <!-- Failure badges -->
  <div class="fail-badge" style="left: 597px; top: 238px;">Text = 0 chars</div>
  <div class="fail-badge" style="left: 875px; top: 238px;">Empty Chunk</div>

  <!-- Stage 1 -->
  <div class="box c-blue" style="left: 0px; top: 0px; width: 220px; height: 230px;">
    <div class="title">1. SOURCE</div>
    <div class="divider"></div>
    <div class="content">
      <b>Raw PDF Documents:</b><br>
      • Problem Statements (4 pages, 6.5KB)<br>
      • Event Handbook (26 pages, 28MB)<br>
      • Judging Rubrics (5 pages, 109KB)<br><br>
      <b>Path:</b> <code>data/raw/</code><br>
      <b>Format:</b> Unstructured PDF
    </div>
  </div>

  <!-- Stage 2 -->
  <div class="box c-purple" style="left: 260px; top: 0px; width: 220px; height: 230px;">
    <div class="title">2. INGEST</div>
    <div class="divider"></div>
    <div class="content">
      <b>Source Resolution:</b><br>
      • <code>resolve_source()</code><br>
      • Unambiguous path selection<br>
      • Existence & permission check<br><br>
      <b>Stage Contract:</b><br>
      Source file exists and is readable under <code>RAW_DIR</code>.
    </div>
  </div>

  <!-- Stage 3 -->
  <div class="box c-emerald" style="left: 520px; top: 0px; width: 230px; height: 230px;">
    <div class="title">3. INSPECT</div>
    <div class="divider"></div>
    <div class="content">
      <b>Document Inspection:</b><br>
      • Page count & character validation<br>
      • Check extractability with <code>pypdf</code><br>
      • Layout & whitespace noise check<br><br>
      <b>Contract:</b> Extractable text &gt; 0
    </div>
  </div>

  <!-- Failure 1 -->
  <div class="box c-fail" style="left: 520px; top: 260px; width: 230px; height: 130px; padding: 10px 14px;">
    <div class="title" style="color: #dc2626; font-size: 11.5px; margin-bottom: 4px;">FAILURE POINT 1: Scanned / Empty PDF</div>
    <div class="content" style="font-size: 10.5px; line-height: 1.4;">
      <b>Condition:</b> PDF contains scanned images with 0 extractable text characters.<br>
      <b>System Response:</b> Pipeline throws <code>ValueError</code> with actionable alert: <i>'Scanned PDFs may require OCR.'</i> Halts immediately.
    </div>
  </div>

  <!-- Stage 4 -->
  <div class="box c-indigo" style="left: 790px; top: 0px; width: 240px; height: 230px;">
    <div class="title">4. PREPARE / TRANSFORM</div>
    <div class="divider"></div>
    <div class="content">
      <b>Text Normalization & Chunking:</b><br>
      • Whitespace sanitation: <code>re.sub([ \t]+)</code><br>
      • <b>Paragraph-Aware Splitter</b> (size=500)<br>
      • Splits on <code>\n\s*\n</code> to preserve complete track problem descriptions<br>
      • Produces 12 coherent chunks (vs 14 fragmented fixed chunks)
    </div>
  </div>

  <!-- Failure 2 -->
  <div class="box c-fail" style="left: 790px; top: 260px; width: 240px; height: 130px; padding: 10px 14px;">
    <div class="title" style="color: #dc2626; font-size: 11.5px; margin-bottom: 4px;">FAILURE POINT 2: Chunk Parsing Truncation</div>
    <div class="content" style="font-size: 10.5px; line-height: 1.4;">
      <b>Condition:</b> Regex split yields 0 chunks or an empty string chunk.<br>
      <b>System Response:</b> Pipeline triggers <code>assert all(row['text'].strip())</code>, raises <code>ValueError</code>, and prevents corrupt disk write.
    </div>
  </div>

  <!-- Stage 5 -->
  <div class="box c-amber" style="left: 1070px; top: 0px; width: 230px; height: 230px;">
    <div class="title">5. VALIDATE OUTPUT</div>
    <div class="divider"></div>
    <div class="content">
      <b>Stage Contract Validation:</b><br>
      • File exists & <code>st_size &gt; 0</code><br>
      • Exported JSONL row count matches in-memory record count (12 chunks)<br>
      • Output path: <code>data/pipeline_v1/</code>
    </div>
  </div>

  <!-- Stage 6 -->
  <div class="box c-lineage" style="left: 1340px; top: 0px; width: 234px; height: 230px;">
    <div class="title">6. RECORD LINEAGE</div>
    <div class="divider"></div>
    <div class="content">
      <b>Provenance & Repeatability:</b><br>
      • Source SHA-256 fingerprinting<br>
      • Output SHA-256 fingerprinting<br>
      • Serializes <code>pipeline_manifest.json</code><br>
      • Repeatability smoke check: Re-runs pipeline & asserts exact hash match
    </div>
  </div>

  <!-- Traceability Callout Box -->
  <div class="box c-trace" style="left: 0px; top: 420px; width: 1574px; height: 150px;">
    <div class="title" style="font-size: 13px;">Traceability to Topic 2 Architecture & Requirements</div>
    <div class="divider"></div>
    <div class="content" style="line-height: 1.6;">
      • <b>Domain Knowledge Component (RAG):</b> Directly feeds into the Feasibility & Scoping Engine defined in Week 2 V1 Architecture.<br>
      • <b>FR4 & RAI4 (Verifiable Citations & Transparency):</b> Every chunk preserves <code>source_sha256</code> and <code>record_id</code> to allow exact clause citations in generated scorecards.<br>
      • <b>NFR2 (Correctness &ge; 85%):</b> Paragraph-aware splitting eliminates sentence slicing, guaranteeing high contextual groundedness.<br>
      • <b>NFR5 (Maintainability):</b> Batch pipeline re-indexes updated hackathon PDFs in &lt; 2 seconds (exceeding the &lt; 5-minute requirement).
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
    "--window-size=1654,650",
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

# Dynamic IHDR calculation
ihdr_len = int.from_bytes(png_data[8:12], "big")
ihdr_end = 8 + 4 + 4 + ihdr_len + 4
new_png = png_data[:ihdr_end] + text_chunk + png_data[ihdr_end:]

with open(png_path, "wb") as f:
    f.write(new_png)

if os.path.exists(temp_html):
    os.remove(temp_html)

print("SUCCESS: week3_pipeline_diagram.png successfully regenerated with valid embedded Draw.io metadata!")
