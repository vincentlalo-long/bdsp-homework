import os
import re
import subprocess
import markdown
import pypdf

script_dir = r"D:\BigData\Assignment3\report"
md_path = os.path.join(script_dir, "HW3_Report.md")
html_path = os.path.join(script_dir, "HW3_Report.html")
pdf_path = os.path.join(script_dir, "HW3_Report.pdf")

with open(md_path, "r", encoding="utf-8") as f:
    md_text = f.read()

# Filter out initial markdown title & metadata since we have our custom Word header block
lines = md_text.split("\n")
content_lines = []
skip_header = True
for line in lines:
    if line.strip().startswith("## 1. Environment and Data"):
        skip_header = False
    if not skip_header:
        content_lines.append(line)

content_md = "\n".join(content_lines)

# Convert markdown to html with tables and fenced_code
html_body = markdown.markdown(content_md, extensions=['tables', 'fenced_code'])

# Replace raw image paragraphs with clean centered vertical img-card blocks
img_pattern = re.compile(r'<p><img\s+alt=["\'](.*?)["\']\s+src=["\'](.*?)["\']\s*/?>\s*<em>(.*?)</em></p>', re.DOTALL)

def img_repl(m):
    alt = m.group(1)
    src = m.group(2)
    cap = m.group(3)
    return f'''<div class="img-card"><img src="{src}" alt="{alt}"><p class="caption">{cap}</p></div>'''

html_body, count = img_pattern.subn(img_repl, html_body)
print(f"Replaced {count} images with vertical img-card blocks.")

# Clean page breaks for sections to prevent awkward orphan headers
html_body = html_body.replace('<h3>2.4 MongoDB:', '<div style="page-break-before: always;"></div>\n<h3>2.4 MongoDB:')
html_body = html_body.replace('<h2>3. Experiments', '<div style="page-break-before: always;"></div>\n<h2>3. Experiments')

# Build complete HTML with genuine Microsoft Word print styling matching 4-6 pages target
html_full = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Báo cáo Assignment 3 - Nguyễn Đăng Long - 202400057</title>
<style>
  @page {{
    size: A4;
    margin: 0.85cm 1.1cm 0.85cm 1.1cm;
  }}
  body {{
    font-family: 'Times New Roman', Times, serif;
    font-size: 9.2pt;
    line-height: 1.18;
    color: #111;
  }}
  
  /* Header block */
  .header-block {{
    margin-bottom: 6px;
    text-align: center;
  }}
  .header-block h1 {{
    font-size: 13pt;
    font-weight: bold;
    text-transform: uppercase;
    margin: 1px 0 2px 0;
    color: #000;
  }}
  .header-block .sub-topic {{
    font-size: 10pt;
    font-style: italic;
    margin: 1px 0 6px 0;
    color: #222;
  }}
  .meta-info {{
    font-size: 9.5pt;
    line-height: 1.3;
    text-align: left;
    display: inline-block;
    margin: 2px auto;
  }}
  .meta-info p {{
    margin: 1px 0;
  }}
  hr.divider {{
    border: none;
    border-top: 1.5px solid #333;
    margin: 4px 0 8px 0;
  }}

  /* Headings: plain Word student style */
  h2 {{
    font-size: 11pt;
    font-weight: bold;
    color: #000;
    margin-top: 8px;
    margin-bottom: 3px;
    break-after: avoid;
  }}
  h3 {{
    font-size: 9.8pt;
    font-weight: bold;
    color: #000;
    margin-top: 6px;
    margin-bottom: 2px;
    break-after: avoid;
  }}
  
  p {{
    margin-top: 2px;
    margin-bottom: 2px;
    text-align: justify;
  }}
  ul, ol {{
    margin-top: 2px;
    margin-bottom: 3px;
    padding-left: 18px;
  }}
  li {{
    margin-bottom: 1.5px;
    text-align: justify;
  }}

  /* Code blocks: simple Courier/Consolas */
  pre {{
    background-color: #f7f7f7;
    border: 1px solid #ccc;
    padding: 3px 6px;
    font-family: Consolas, 'Courier New', monospace;
    font-size: 7.5pt;
    line-height: 1.15;
    white-space: pre-wrap;
    word-break: break-all;
    overflow-x: hidden;
    margin: 3px 0;
  }}
  code {{
    font-family: Consolas, 'Courier New', monospace;
    font-size: 8pt;
    background-color: #f0f0f0;
    padding: 1px 2px;
    border-radius: 2px;
  }}
  pre code {{
    background-color: transparent;
    padding: 0;
  }}

  /* Tables: plain Word table grid */
  table {{
    border-collapse: collapse;
    width: 100%;
    margin: 4px 0;
    font-size: 8pt;
  }}
  tr {{
    break-inside: avoid;
  }}
  th, td {{
    border: 1px solid #333;
    padding: 3px 5px;
    vertical-align: top;
  }}
  th {{
    background-color: #f0f0f0;
    font-weight: bold;
    text-align: center;
  }}

  /* Images: centered, prominent, vertical layout */
  .img-card {{
    text-align: center;
    margin: 5px auto;
    break-inside: avoid;
  }}
  .img-card img {{
    max-width: 85%;
    max-height: 200px;
    object-fit: contain;
    border: 1px solid #777;
    display: block;
    margin: 0 auto;
  }}
  .img-card .caption {{
    font-size: 8.2pt;
    font-style: italic;
    color: #333;
    text-align: center;
    margin-top: 2px;
    margin-bottom: 3px;
    line-height: 1.15;
  }}

  hr {{
    border: 0;
    border-top: 1px solid #ccc;
    margin: 5px 0;
  }}
</style>
</head>
<body>

<div class="header-block">
  <h1>BÁO CÁO ASSIGNMENT 3</h1>
  <p class="sub-topic">A Small Data Pipeline with HDFS, Kafka, Spark, NoSQL and Presto</p>
  
  <div style="text-align: left; width: 100%;">
    <div class="meta-info">
      <p><strong>Mã HP:</strong> IT4931 - BigData Storage and Processing</p>
      <p><strong>Họ và tên:</strong> Nguyễn Đăng Long</p>
      <p><strong>MSSV:</strong> 202400057</p>
    </div>
  </div>
</div>

<hr class="divider">

{html_body}

</body>
</html>
"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_full)

print("Saved HTML:", html_path)

edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
cmd = [
    edge_exe,
    "--headless",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={pdf_path}",
    html_path
]

print("Rendering PDF via Microsoft Edge headless...")
res = subprocess.run(cmd, capture_output=True, text=True)

if os.path.exists(pdf_path):
    size = os.path.getsize(pdf_path)
    reader = pypdf.PdfReader(pdf_path)
    num_pages = len(reader.pages)
    print(f"SUCCESS: Generated {pdf_path}")
    print(f"Size: {size} bytes, Total Pages: {num_pages}")
else:
    print("FAILED to create PDF")
