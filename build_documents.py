#!/usr/bin/env python3
"""Build documents.html from every .md file inside document_md/.

Each markdown file is rendered as a stacked section headed by its file name,
with a sticky table-of-contents listing all files.

Usage:  python3 build_documents.py
Requires: pip install markdown
"""
import base64
import html
import pathlib
import re
from datetime import datetime, timezone

import markdown

ROOT = pathlib.Path(__file__).resolve().parent
MD_DIR = ROOT / "document_md"
OUTPUT = ROOT / "documents.html"

md_extensions = ["tables", "fenced_code", "codehilite", "toc", "sane_lists"]


def slugify(name: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", pathlib.Path(name).stem.lower()).strip("-")
    return s or "doc"


def title_of(text: str, fallback: str) -> str:
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("#"):
            return line.lstrip("#").strip()
        if line:
            return fallback
    return fallback


def _process_file(f: pathlib.Path, dir_prefix: str = "") -> dict:
    raw = f.read_text(encoding="utf-8")
    body = markdown.markdown(raw, extensions=md_extensions)
    fname = f.name
    rel_path = f"{dir_prefix}/{fname}" if dir_prefix else fname
    slug_key = slugify(dir_prefix + "-" + fname) if dir_prefix else slugify(fname)
    anchor = f"doc-{slug_key}"
    title = title_of(raw, fname)
    updated = datetime.fromtimestamp(f.stat().st_mtime, tz=timezone.utc).strftime("%d %b %Y")
    raw_b64 = base64.b64encode(raw.encode("utf-8")).decode("ascii")
    return dict(
        anchor=anchor, title=title, updated=updated, body=body,
        raw_b64=raw_b64, fname=fname,
        fname_esc=html.escape(fname),
        rel_path=rel_path,
        rel_path_esc=html.escape(rel_path),
    )


def _make_section(item: dict) -> str:
    return (
        f'<section class="doc-section" id="{item["anchor"]}" '
        f'data-filename="{item["rel_path_esc"]}" data-raw="{item["raw_b64"]}">'
        f'<header class="doc-header">'
        f'<span class="doc-file">{item["fname_esc"]}</span>'
        f'<span class="doc-title">{html.escape(item["title"])}</span>'
        f'<span class="doc-meta">updated {item["updated"]}</span>'
        f'<div class="admin-only doc-admin-actions">'
        f'<button class="doc-edit-btn" onclick="editDoc(this)" '
        f'data-filename="{item["rel_path_esc"]}" title="Edit">✎ Edit</button>'
        f'<button class="doc-del-btn" onclick="deleteDoc(this)" '
        f'data-filename="{item["rel_path_esc"]}" title="Delete">✕ Delete</button>'
        f'</div>'
        f'</header>'
        f'<div class="doc-body">{item["body"]}</div>'
        f'</section>'
    )


def build():
    root_files = sorted(f for f in MD_DIR.iterdir() if f.is_file() and f.suffix == ".md")
    subdirs = sorted(d for d in MD_DIR.iterdir() if d.is_dir())

    dir_data = []
    for d in subdirs:
        files = sorted(d.glob("*.md"))
        if files:
            dir_data.append((d.name, files))

    total = len(root_files) + sum(len(fs) for _, fs in dir_data)
    if total == 0:
        raise SystemExit(f"No .md files found in {MD_DIR}")

    exp_parts: list[str] = []   # explorer sidebar
    section_parts: list[str] = []  # main content

    # Root files
    for f in root_files:
        item = _process_file(f)
        exp_parts.append(
            f'<a class="exp-file" href="#{item["anchor"]}" data-anchor="{item["anchor"]}">'
            f'<span class="exp-file-icon">◦</span>'
            f'<span class="exp-file-name">{item["fname_esc"]}</span></a>'
        )
        section_parts.append(_make_section(item))

    # Subdirectories
    for dir_name, files in dir_data:
        dir_slug = slugify(dir_name)
        folder_id = f"xf-{dir_slug}"
        content_id = f"xfc-{dir_slug}"
        dir_name_esc = html.escape(dir_name)

        child_links = []
        for f in files:
            item = _process_file(f, dir_name)
            child_links.append(
                f'<a class="exp-file exp-child" href="#{item["anchor"]}" data-anchor="{item["anchor"]}">'
                f'<span class="exp-file-icon">◦</span>'
                f'<span class="exp-file-name">{item["fname_esc"]}</span></a>'
            )
            section_parts.append(_make_section(item))

        exp_parts.append(
            f'<button class="exp-folder" id="{folder_id}" onclick="toggleExpFolder(\'{folder_id}\')" aria-expanded="true">'
            f'<span class="exp-arrow">▾</span>'
            f'<span class="exp-folder-name">{dir_name_esc}</span>'
            f'<span class="exp-folder-count">{len(files)}</span></button>'
            f'<div class="exp-folder-files" id="{content_id}">'
            + "\n".join(child_links) +
            f'</div>'
        )

        section_parts.insert(
            len(section_parts) - len(files),
            f'<div class="folder-divider" id="fdiv-{dir_slug}">'
            f'<span class="fdiv-icon">▸</span>'
            f'<span class="fdiv-name">{dir_name_esc}</span>'
            f'<span class="fdiv-count">{len(files)} files</span>'
            f'</div>',
        )

    generated = datetime.now(timezone.utc).strftime("%d %b %Y, %H:%M UTC")


    page = f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <script>(function(){{var K="rn-theme-manual",D=K+"-date";function h(){{var n=new Date(),u=n.getTime()+n.getTimezoneOffset()*60000,i=new Date(u+19800000);return i.getHours();}}function d(){{var n=new Date(),u=n.getTime()+n.getTimezoneOffset()*60000,i=new Date(u+19800000);return i.getFullYear()+"-"+i.getMonth()+"-"+i.getDate();}}var m=localStorage.getItem(K),day=localStorage.getItem(D),today=d();document.documentElement.setAttribute("data-theme",(m&&day===today)?m:((h()>=6&&h()<19)?"light":"dark"));}})()</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Documents · Rahul Naik</title>
<meta name="description" content="All project documents in one place — markdown files rendered for easy reading.">
<link rel="stylesheet" href="assets/css/theme.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/github-dark.min.css">
<style>
body {{
  background: var(--bg);
  color: var(--text);
  font-family: var(--font-body);
  margin: 0;
}}

.page-wrap {{ padding-top: 60px; }}

.page-head {{
  max-width: 1300px;
  margin: 0 auto;
  padding: 3.5rem 2rem 1.5rem;
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 1.5rem;
  flex-wrap: wrap;
}}

.page-head-text {{ flex: 1; min-width: 0; }}

.page-eyebrow {{
  font-family: var(--font-mono);
  font-size: 0.6rem;
  letter-spacing: 0.25em;
  text-transform: uppercase;
  color: var(--cyan);
  margin-bottom: 0.8rem;
}}

.page-title {{
  font-family: var(--font-display);
  font-size: clamp(1.8rem, 4vw, 2.6rem);
  margin: 0 0 0.5rem;
}}

.page-sub {{
  color: var(--text2);
  font-size: 0.95rem;
  margin: 0;
}}

.admin-toggle-btn {{
  flex-shrink: 0;
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text2);
  font-family: var(--font-mono);
  font-size: 0.72rem;
  letter-spacing: 0.08em;
  padding: 0.5rem 1rem;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  gap: 0.4rem;
}}

.admin-toggle-btn:hover, .admin-toggle-btn.active {{
  border-color: var(--cyan);
  color: var(--cyan);
  background: var(--s2);
}}

.layout {{
  max-width: 1300px;
  margin: 0 auto;
  padding: 1rem 2rem 5rem;
  display: grid;
  grid-template-columns: 220px 1fr;
  gap: 2rem;
  align-items: start;
}}

/* ── VS Code-style Explorer ── */
.explorer {{
  position: sticky;
  top: 84px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 0.75rem 0 0.75rem;
  max-height: calc(100vh - 120px);
  overflow-y: auto;
  overflow-x: hidden;
  font-family: var(--font-mono);
  font-size: 0.75rem;
}}

.exp-label {{
  font-size: 0.58rem;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--muted);
  padding: 0 0.9rem 0.6rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
}}

.exp-total {{
  background: var(--s2);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 0.1rem 0.4rem;
  font-size: 0.6rem;
}}

.exp-file {{
  display: flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.3rem 0.9rem;
  color: var(--text2);
  text-decoration: none;
  transition: background 0.15s, color 0.15s;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}}

.exp-file:hover {{
  background: var(--s2);
  color: var(--text);
}}

.exp-file.active {{
  background: rgba(0,212,255,0.08);
  color: var(--cyan);
  border-right: 2px solid var(--cyan);
}}

.exp-file-icon {{
  color: var(--muted);
  font-size: 0.65rem;
  flex-shrink: 0;
}}

.exp-file-name {{
  overflow: hidden;
  text-overflow: ellipsis;
  flex: 1;
}}

.exp-child {{
  padding-left: 1.6rem;
}}

.exp-folder {{
  display: flex;
  align-items: center;
  gap: 0.4rem;
  width: 100%;
  padding: 0.35rem 0.9rem;
  background: none;
  border: none;
  color: var(--text);
  font-family: var(--font-mono);
  font-size: 0.75rem;
  font-weight: 600;
  cursor: pointer;
  text-align: left;
  transition: background 0.15s;
  margin-top: 0.3rem;
}}

.exp-folder:hover {{
  background: var(--s2);
}}

.exp-arrow {{
  font-size: 0.7rem;
  color: var(--muted);
  flex-shrink: 0;
  transition: transform 0.15s;
}}

.exp-folder[aria-expanded="false"] .exp-arrow {{
  transform: rotate(-90deg);
}}

.exp-folder-name {{
  flex: 1;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}}

.exp-folder-count {{
  font-size: 0.6rem;
  color: var(--muted);
  background: var(--s2);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 0.05rem 0.35rem;
  flex-shrink: 0;
}}

.exp-folder-files {{
  overflow: hidden;
  transition: max-height 0.2s ease;
}}

.exp-folder-files.collapsed {{
  max-height: 0 !important;
}}

/* ── Folder divider in main content ── */
.folder-divider {{
  display: flex;
  align-items: center;
  gap: 0.6rem;
  padding: 0.5rem 0;
  margin: 0.5rem 0 1rem;
  border-bottom: 1px solid var(--border);
  scroll-margin-top: 90px;
}}

.fdiv-icon {{
  color: var(--cyan);
  font-size: 0.85rem;
}}

.fdiv-name {{
  font-family: var(--font-display);
  font-size: 1rem;
  font-weight: 700;
  color: var(--text);
}}

.fdiv-count {{
  font-family: var(--font-mono);
  font-size: 0.65rem;
  color: var(--muted);
  margin-left: auto;
}}

.toc-new-btn {{
  display: block;
  width: 100%;
  margin-top: 1rem;
  padding: 0.5rem;
  background: transparent;
  border: 1px dashed var(--border);
  border-radius: 6px;
  color: var(--muted);
  font-family: var(--font-mono);
  font-size: 0.7rem;
  cursor: pointer;
  transition: all 0.2s;
  text-align: center;
}}

.toc-new-btn:hover {{
  border-color: var(--cyan);
  color: var(--cyan);
  background: var(--s2);
}}

/* ── Admin controls ── */
.admin-only {{
  display: none;
}}

body.admin-mode .admin-only {{
  display: flex;
}}

.admin-bar {{
  display: none;
  max-width: 1300px;
  margin: 0 auto;
  padding: 0 2rem 1rem;
}}

body.admin-mode .admin-bar {{
  display: flex;
  align-items: center;
  gap: 1rem;
  flex-wrap: wrap;
}}

.admin-status {{
  font-family: var(--font-mono);
  font-size: 0.7rem;
  color: var(--muted);
  flex: 1;
}}

.admin-status.ready {{ color: var(--green); }}
.admin-status.warn {{ color: var(--cyan); }}

@keyframes nudge-btn {{
  0%,100% {{ transform: translateX(0); }}
  20%  {{ transform: translateX(-6px); }}
  40%  {{ transform: translateX(5px); }}
  60%  {{ transform: translateX(-4px); }}
  80%  {{ transform: translateX(3px); }}
}}

.admin-pick-btn.nudge {{ animation: nudge-btn 0.45s ease; border-color: var(--cyan); color: var(--cyan); }}

.admin-pick-btn, .admin-new-btn {{
  padding: 0.4rem 1rem;
  border-radius: 7px;
  font-family: var(--font-mono);
  font-size: 0.72rem;
  cursor: pointer;
  transition: all 0.2s;
}}

.admin-pick-btn {{
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text2);
}}

.admin-pick-btn:hover {{
  border-color: var(--cyan);
  color: var(--cyan);
}}

.admin-upload-btn {{
  padding: 0.4rem 1rem;
  border-radius: 7px;
  font-family: var(--font-mono);
  font-size: 0.72rem;
  cursor: pointer;
  transition: all 0.2s;
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text2);
}}

.admin-upload-btn:hover {{
  border-color: var(--green);
  color: var(--green);
}}

.admin-gh-btn {{
  padding: 0.4rem 1rem;
  border-radius: 7px;
  font-family: var(--font-mono);
  font-size: 0.72rem;
  cursor: pointer;
  transition: all 0.2s;
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text2);
}}

.admin-gh-btn:hover {{
  border-color: var(--cyan);
  color: var(--cyan);
}}

.admin-gh-btn.connected {{
  border-color: var(--green);
  color: var(--green);
}}

.admin-new-btn {{
  background: var(--cyan);
  border: none;
  color: #000;
  font-weight: 700;
}}

.admin-new-btn:hover {{
  opacity: 0.85;
}}

.doc-admin-actions {{
  display: flex;
  align-items: center;
  gap: 0.4rem;
  margin-left: auto;
}}

.doc-edit-btn, .doc-del-btn {{
  align-items: center;
  gap: 0.3rem;
  padding: 0.3rem 0.7rem;
  background: transparent;
  border: 1px solid var(--border);
  border-radius: 6px;
  font-family: var(--font-mono);
  font-size: 0.65rem;
  cursor: pointer;
  transition: all 0.2s;
}}

.doc-edit-btn {{
  color: var(--muted);
}}

.doc-edit-btn:hover {{
  border-color: var(--cyan);
  color: var(--cyan);
  background: var(--s2);
}}

.doc-del-btn {{
  color: var(--muted);
}}

.doc-del-btn:hover {{
  border-color: #e74c3c;
  color: #e74c3c;
  background: rgba(231, 76, 60, 0.07);
}}

/* ── Sections ── */
.docs {{
  min-width: 0;
}}

.doc-section {{
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 2rem;
  margin-bottom: 2rem;
  scroll-margin-top: 90px;
}}

.doc-header {{
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 0.6rem 1rem;
  padding-bottom: 1.2rem;
  margin-bottom: 1.5rem;
  border-bottom: 1px solid var(--border);
}}

.doc-file {{
  font-family: var(--font-mono);
  font-size: 0.8rem;
  color: var(--cyan);
  background: var(--s2);
  border: 1px solid var(--border);
  padding: 0.25rem 0.7rem;
  border-radius: 6px;
}}

.doc-title {{
  font-family: var(--font-display);
  font-size: 1.15rem;
  font-weight: 700;
}}

.doc-meta {{
  margin-left: auto;
  font-family: var(--font-mono);
  font-size: 0.65rem;
  color: var(--muted);
  letter-spacing: 0.08em;
}}

body.admin-mode .doc-meta {{
  margin-left: 0;
}}

/* ── Markdown body ── */
.doc-body {{ line-height: 1.7; font-size: 0.95rem; color: var(--text); }}
.doc-body h1, .doc-body h2, .doc-body h3 {{
  font-family: var(--font-display);
  color: var(--text);
  scroll-margin-top: 90px;
}}
.doc-body h1 {{ font-size: 1.6rem; margin: 2rem 0 1rem; }}
.doc-body h2 {{ font-size: 1.25rem; margin: 1.8rem 0 0.8rem; padding-bottom: 0.4rem; border-bottom: 1px solid var(--border); }}
.doc-body h3 {{ font-size: 1.05rem; margin: 1.5rem 0 0.6rem; }}
.doc-body p {{ margin: 0.8rem 0; color: var(--text2); }}
.doc-body a {{ color: var(--cyan); text-decoration: none; }}
.doc-body a:hover {{ text-decoration: underline; }}
.doc-body ul, .doc-body ol {{ color: var(--text2); padding-left: 1.4rem; }}
.doc-body li {{ margin: 0.35rem 0; }}
.doc-body code {{
  font-family: var(--font-mono);
  font-size: 0.82em;
  background: var(--s2);
  border: 1px solid var(--border);
  border-radius: 5px;
  padding: 0.1rem 0.4rem;
  color: var(--green);
}}
.doc-body pre {{
  background: var(--bg1);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 1.1rem;
  overflow-x: auto;
}}
.doc-body pre code {{ background: none; border: none; padding: 0; color: var(--text); }}
.doc-body blockquote {{
  margin: 1rem 0;
  padding: 0.5rem 1.2rem;
  border-left: 3px solid var(--cyan);
  background: var(--s2);
  border-radius: 0 8px 8px 0;
  color: var(--text2);
}}
.doc-body table {{
  width: 100%;
  border-collapse: collapse;
  margin: 1.2rem 0;
  font-size: 0.85rem;
  display: block;
  overflow-x: auto;
}}
.doc-body th {{
  background: var(--s2);
  font-family: var(--font-mono);
  font-size: 0.72rem;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--cyan);
  text-align: left;
}}
.doc-body th, .doc-body td {{
  border: 1px solid var(--border);
  padding: 0.55rem 0.8rem;
  vertical-align: top;
}}
.doc-body tr:nth-child(even) td {{ background: var(--s2); }}
.doc-body hr {{ border: none; border-top: 1px solid var(--border); margin: 2rem 0; }}
.doc-body img {{ max-width: 100%; border-radius: 8px; }}

/* ── Modal ── */
.modal-overlay {{
  display: none;
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.6);
  z-index: 9000;
  align-items: center;
  justify-content: center;
  padding: 1rem;
}}

.modal-overlay.open {{
  display: flex;
}}

.modal {{
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 2rem;
  width: 100%;
  max-width: 640px;
  max-height: 90vh;
  overflow-y: auto;
  position: relative;
}}

.modal-title {{
  font-family: var(--font-display);
  font-size: 1.1rem;
  font-weight: 700;
  margin: 0 0 1.5rem;
}}

.modal-close {{
  position: absolute;
  top: 1rem;
  right: 1rem;
  background: none;
  border: none;
  color: var(--muted);
  font-size: 1.1rem;
  cursor: pointer;
  padding: 0.3rem 0.6rem;
  border-radius: 6px;
  transition: all 0.2s;
}}

.modal-close:hover {{
  color: var(--text);
  background: var(--s2);
}}

.form-group {{ margin-bottom: 1.2rem; }}

.form-label {{
  display: block;
  font-family: var(--font-mono);
  font-size: 0.65rem;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  color: var(--muted);
  margin-bottom: 0.4rem;
}}

.form-input {{
  display: block;
  width: 100%;
  background: var(--bg);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 0.6rem 0.9rem;
  color: var(--text);
  font-family: var(--font-mono);
  font-size: 0.85rem;
  box-sizing: border-box;
  transition: border-color 0.2s;
}}

.form-input:focus {{
  outline: none;
  border-color: var(--cyan);
}}

.form-textarea {{
  resize: vertical;
  min-height: 220px;
  font-size: 0.82rem;
  line-height: 1.5;
}}

.modal-actions {{
  display: flex;
  gap: 0.75rem;
  justify-content: flex-end;
  margin-top: 1.5rem;
}}

.btn-secondary {{
  padding: 0.5rem 1.1rem;
  background: var(--s2);
  border: 1px solid var(--border);
  border-radius: 8px;
  color: var(--text2);
  font-family: var(--font-mono);
  font-size: 0.75rem;
  cursor: pointer;
  transition: all 0.2s;
}}

.btn-secondary:hover {{
  border-color: var(--cyan);
  color: var(--cyan);
}}

.btn-primary {{
  padding: 0.5rem 1.3rem;
  background: var(--cyan);
  border: none;
  border-radius: 8px;
  color: #000;
  font-family: var(--font-mono);
  font-size: 0.75rem;
  font-weight: 700;
  cursor: pointer;
  transition: opacity 0.2s;
}}

.btn-primary:hover {{
  opacity: 0.85;
}}

.modal-hint {{
  margin-top: 1rem;
  padding: 0.7rem 1rem;
  background: var(--bg);
  border: 1px solid var(--border);
  border-radius: 8px;
  font-family: var(--font-mono);
  font-size: 0.7rem;
  color: var(--muted);
  line-height: 1.6;
}}

.modal-hint code {{
  color: var(--cyan);
  font-size: 0.75rem;
}}

/* ── Delete confirm modal ── */
.del-filename {{
  font-family: var(--font-mono);
  font-size: 0.85rem;
  color: var(--cyan);
  background: var(--s2);
  padding: 0.4rem 0.8rem;
  border-radius: 6px;
  display: inline-block;
  margin: 0.5rem 0 1rem;
}}

.del-warning {{
  color: var(--text2);
  font-size: 0.9rem;
  margin-bottom: 1.2rem;
}}

/* ── Post-action banner ── */
.rebuild-banner {{
  display: none;
  position: fixed;
  bottom: 1.5rem;
  left: 50%;
  transform: translateX(-50%);
  background: var(--surface);
  border: 1px solid var(--cyan);
  border-radius: 10px;
  padding: 0.7rem 1.4rem;
  font-family: var(--font-mono);
  font-size: 0.72rem;
  color: var(--text);
  z-index: 8000;
  box-shadow: 0 4px 24px rgba(0,0,0,0.3);
  max-width: 90vw;
  text-align: center;
}}

.rebuild-banner.show {{ display: block; }}
.rebuild-banner code {{ color: var(--cyan); }}
.rebuild-banner-close {{
  margin-left: 1rem;
  cursor: pointer;
  color: var(--muted);
  background: none;
  border: none;
  font-size: 1rem;
  vertical-align: middle;
}}

.footer-note {{
  max-width: 1300px;
  margin: 0 auto;
  padding: 0 2rem 3rem;
  text-align: center;
  font-family: var(--font-mono);
  font-size: 0.65rem;
  color: var(--muted);
  letter-spacing: 0.1em;
}}

@media (max-width: 900px) {{
  .layout {{ grid-template-columns: 1fr; }}
  .explorer {{ position: static; max-height: 260px; border-radius: 10px; }}
  .doc-section {{ padding: 1.4rem; }}
  .doc-meta {{ margin-left: 0; }}
  .page-head {{ align-items: flex-start; flex-direction: column; }}
}}
</style>
</head>
<body>

<div class="hexgrid"></div>
<div class="glow-overlay" style="background:radial-gradient(ellipse 60% 40% at 20% 20%,rgba(0,212,255,0.03),transparent)"></div>

<nav class="site-nav">
  <a class="nav-logo" href="/index.html">RN <span class="dot"></span></a>
  <div class="nav-links" id="nav-links">
    <a href="/index.html">Home</a>
    <div class="nav-item">
      <button class="nav-btn" aria-haspopup="true">Projects <span class="nav-arrow">▾</span></button>
      <div class="nav-dropdown">
        <a href="/projects/loaniq.html">LoanIQ — Underwriter Agent</a>
        <a href="/projects/salesforce-agent.html">Salesforce AI Agent</a>
        <a href="/projects/findocqa.html">FinDoc QA</a>
        <a href="/projects/finbot.html">FinBot</a>
        <a href="/projects/wfo-risk.html">WFO Risk Engine</a>
        <hr>
        <a href="/projects/evolution.html">Technical Journey</a>
      </div>
    </div>
    <div class="nav-item">
      <button class="nav-btn" aria-haspopup="true">Study <span class="nav-arrow">▾</span></button>
      <div class="nav-dropdown">
        <a href="/study/index.html">Study Hub</a>
        <a href="/study/guide.html">Complete Guide</a>
        <a href="/study/checklist.html">Interview Checklist</a>
        <a href="/study/scenarios.html">100 Scenarios</a>
        <a href="/study/architecture.html">Architecture Map</a>
      </div>
    </div>
    <a href="/documents.html" class="active">Documents</a>
    <a href="/index.html#contact">Contact</a>
  </div>
  <div class="nav-right">
    <div class="theme-toggle" role="button" aria-label="Toggle theme">
      <div class="toggle-track"><div class="toggle-thumb"></div></div>
      <span class="theme-label">LIGHT</span>
    </div>
    <button class="hamburger" id="hamburger" aria-label="Open menu">
      <span></span><span></span><span></span>
    </button>
  </div>
</nav>

<div class="page-wrap">

  <div class="page-head">
    <div class="page-head-text">
      <div class="page-eyebrow">// documentation</div>
      <h1 class="page-title">Documents</h1>
      <p class="page-sub">{total} markdown documents across {len(dir_data)} folders.</p>
    </div>
    <button class="admin-toggle-btn" id="adminToggleBtn" onclick="toggleAdmin()" title="Toggle admin mode (Shift+A)">
      ⚙ Admin
    </button>
  </div>

  <div class="admin-bar">
    <span class="admin-status warn" id="adminStatus">Connect GitHub to save directly to the repo</span>
    <button class="admin-gh-btn" id="adminGhBtn" onclick="openGhModal()">🔗 GitHub</button>
    <button class="admin-pick-btn" onclick="pickFolder()">📁 Local Folder</button>
    <button class="admin-upload-btn" onclick="uploadDocs()">⬆ Upload .md</button>
    <button class="admin-new-btn" onclick="openNewModal()">＋ New Document</button>
    <input type="file" id="uploadInput" accept=".md" multiple style="display:none">
  </div>

  <div class="layout">
    <nav class="explorer" aria-label="Document explorer">
      <div class="exp-label">DOCUMENT_MD <span class="exp-total">{total}</span></div>
      {chr(10).join(exp_parts)}
      <button class="admin-only toc-new-btn" onclick="openNewModal()">＋ New</button>
    </nav>

    <main class="docs">
      {chr(10).join(section_parts)}
    </main>
  </div>

  <div class="footer-note">generated {generated} · rahulnaik99.github.io/documents.html</div>
</div>

<!-- New document modal -->
<div class="modal-overlay" id="newDocModal" onclick="closeNewModal(event)">
  <div class="modal">
    <button class="modal-close" onclick="closeNewModal()">✕</button>
    <div class="modal-title">New Document</div>
    <div class="form-group">
      <label class="form-label" for="newFilename">Filename</label>
      <input class="form-input" type="text" id="newFilename" placeholder="my-notes" spellcheck="false">
    </div>
    <div class="form-group">
      <label class="form-label" for="newContent">Content (Markdown)</label>
      <textarea class="form-input form-textarea" id="newContent" placeholder="# Title&#10;&#10;Write your markdown here..."></textarea>
    </div>
    <div class="modal-hint" id="newHint">
      Select a folder first using <strong>Pick Folder</strong>, then click Save — the file will be written directly to <code>document_md/</code>.<br>
      After saving: run <code>python build_documents.py</code> then <code>git push</code> to publish.
    </div>
    <div class="modal-actions">
      <button class="btn-secondary" onclick="closeNewModal()">Cancel</button>
      <button class="btn-primary" onclick="saveNewDoc()">Save to document_md/</button>
    </div>
  </div>
</div>

<!-- Delete confirm modal -->
<div class="modal-overlay" id="delDocModal" onclick="closeDelModal(event)">
  <div class="modal">
    <button class="modal-close" onclick="closeDelModal()">✕</button>
    <div class="modal-title">Delete Document</div>
    <p class="del-warning">This will remove the file from <code>document_md/</code>:</p>
    <div class="del-filename" id="delFilename"></div>
    <p class="del-warning">Run <code>python build_documents.py</code> and push after deleting to update the site.</p>
    <div class="modal-actions">
      <button class="btn-secondary" onclick="closeDelModal()">Cancel</button>
      <button class="btn-primary" id="confirmDelBtn" style="background:#e74c3c;" onclick="confirmDelete()">Delete File</button>
    </div>
  </div>
</div>

<!-- GitHub token modal -->
<div class="modal-overlay" id="ghModal" onclick="closeGhModal(event)">
  <div class="modal" style="max-width:440px;">
    <button class="modal-close" onclick="closeGhModal()">✕</button>
    <div class="modal-title">Connect to GitHub</div>
    <p style="font-size:0.85rem;color:var(--text2);margin:0 0 1.2rem;">
      Saves edits directly to <code>rahulnaik99/rahulnaik99.github.io</code>.<br>
      GitHub Actions will auto-rebuild <code>documents.html</code> within ~30 s.
    </p>
    <div class="form-group">
      <label class="form-label" for="ghTokenInput">Personal Access Token</label>
      <input class="form-input" type="password" id="ghTokenInput" placeholder="ghp_..." autocomplete="off">
    </div>
    <div class="modal-hint">
      Create a <strong>classic PAT</strong> with <code>repo</code> scope at
      <code>github.com/settings/tokens</code>.<br>
      Token is kept in <code>sessionStorage</code> only — cleared when the tab closes.
    </div>
    <div class="modal-actions">
      <button class="btn-secondary" onclick="closeGhModal()">Cancel</button>
      <button class="btn-primary" onclick="connectGitHub()">Connect</button>
    </div>
  </div>
</div>

<!-- Admin password modal -->
<div class="modal-overlay" id="pwdModal" onclick="closePwdModal(event)">
  <div class="modal" style="max-width:360px;">
    <button class="modal-close" onclick="closePwdModal()">✕</button>
    <div class="modal-title">Admin Access</div>
    <div class="form-group">
      <label class="form-label" for="adminPwd">Password</label>
      <input class="form-input" type="password" id="adminPwd" placeholder="Enter password" autocomplete="off">
    </div>
    <div class="modal-actions">
      <button class="btn-secondary" onclick="closePwdModal()">Cancel</button>
      <button class="btn-primary" onclick="checkPassword()">Unlock</button>
    </div>
  </div>
</div>

<!-- Edit document modal -->
<div class="modal-overlay" id="editDocModal" onclick="closeEditModal(event)">
  <div class="modal">
    <button class="modal-close" onclick="closeEditModal()">✕</button>
    <div class="modal-title">Edit Document</div>
    <div class="form-group">
      <label class="form-label" for="editFilename">Filename</label>
      <input class="form-input" type="text" id="editFilename" spellcheck="false">
    </div>
    <div class="form-group">
      <label class="form-label" for="editContent">Content (Markdown)</label>
      <textarea class="form-input form-textarea" id="editContent" style="min-height:340px;"></textarea>
    </div>
    <div class="modal-hint">
      <strong>Save</strong> downloads the updated <code>.md</code> file — replace it in <code>document_md/</code> and run
      <code>python build_documents.py &amp;&amp; git push</code> to publish.<br>
      Or use <strong>📁 Pick Folder</strong> in the admin bar first to save directly without downloading.
    </div>
    <div class="modal-actions">
      <button class="btn-secondary" onclick="closeEditModal()">Cancel</button>
      <button class="btn-primary" onclick="saveEditDoc()">Save</button>
    </div>
  </div>
</div>

<!-- Rebuild reminder banner -->
<div class="rebuild-banner" id="rebuildBanner">
  <span class="rebuild-msg">Changes saved. Run: <code>python build_documents.py &amp;&amp; git push</code> to publish.</span>
  <button class="rebuild-banner-close" onclick="document.getElementById('rebuildBanner').classList.remove('show')">✕</button>
</div>

<a href="https://api.whatsapp.com/send/?phone=919591522079" target="_blank" rel="noopener" class="wa-float" aria-label="Chat on WhatsApp">
  <svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>
</a>

<script src="assets/js/main.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/marked@9/marked.min.js"></script>
<script>
  document.querySelectorAll('pre code').forEach(function(el) {{ try {{ hljs.highlightElement(el); }} catch(e) {{}} }});

  // ── Explorer scroll spy ──
  var expLinks = Array.prototype.slice.call(document.querySelectorAll('.exp-file[data-anchor]'));
  var expSections = expLinks.map(function(l) {{ return document.getElementById(l.getAttribute('data-anchor')); }});
  function onScroll() {{
    var y = window.scrollY + 130, idx = 0;
    expSections.forEach(function(s, i) {{ if (s && s.offsetTop <= y) idx = i; }});
    expLinks.forEach(function(l, i) {{ l.classList.toggle('active', i === idx); }});
    // Auto-expand folder of active file
    var active = expLinks[idx];
    if (active && active.closest('.exp-folder-files')) {{
      var fc = active.closest('.exp-folder-files');
      if (fc && fc.classList.contains('collapsed')) {{
        var folderId = fc.id.replace('xfc-', 'xf-');
        toggleExpFolder(folderId, true);
      }}
    }}
  }}
  window.addEventListener('scroll', onScroll, {{ passive: true }});
  onScroll();

  // ── Explorer folder toggle ──
  function toggleExpFolder(folderId, forceOpen) {{
    var btn = document.getElementById(folderId);
    var content = document.getElementById(folderId.replace('xf-', 'xfc-'));
    if (!btn || !content) return;
    var isOpen = btn.getAttribute('aria-expanded') === 'true';
    if (forceOpen && isOpen) return;
    var open = forceOpen !== undefined ? forceOpen : !isOpen;
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open) {{
      content.classList.remove('collapsed');
      content.style.maxHeight = content.scrollHeight + 'px';
    }} else {{
      content.style.maxHeight = content.scrollHeight + 'px';
      requestAnimationFrame(function() {{ content.classList.add('collapsed'); content.style.maxHeight = ''; }});
    }}
  }}

  // Set initial max-heights for open folders
  document.querySelectorAll('.exp-folder-files:not(.collapsed)').forEach(function(fc) {{
    fc.style.maxHeight = fc.scrollHeight + 'px';
  }});

  // ── Admin ──
  var dirHandle = null;
  var pendingDelBtn = null;

  // ── GitHub API ──
  var GH_OWNER = 'rahulnaik99';
  var GH_REPO  = 'rahulnaik99.github.io';
  var GH_BRANCH = 'main';

  function ghToken() {{ return sessionStorage.getItem('gh-token'); }}

  async function ghGetFileSha(filename) {{
    var apiPath = filename.split('/').map(encodeURIComponent).join('/');
    var res = await fetch(
      'https://api.github.com/repos/' + GH_OWNER + '/' + GH_REPO + '/contents/document_md/' + apiPath,
      {{ headers: {{ 'Authorization': 'Bearer ' + ghToken(), 'Accept': 'application/vnd.github+json' }} }}
    );
    if (res.status === 404) return null;
    if (!res.ok) throw new Error('GitHub API ' + res.status);
    return (await res.json()).sha;
  }}

  async function saveToGitHub(filename, content) {{
    var sha = await ghGetFileSha(filename);
    var apiPath = filename.split('/').map(encodeURIComponent).join('/');
    var body = {{
      message: (sha ? 'Update' : 'Add') + ' ' + filename + ' via admin panel',
      content: btoa(unescape(encodeURIComponent(content))),
      branch: GH_BRANCH
    }};
    if (sha) body.sha = sha;
    var res = await fetch(
      'https://api.github.com/repos/' + GH_OWNER + '/' + GH_REPO + '/contents/document_md/' + apiPath,
      {{ method: 'PUT', headers: {{ 'Authorization': 'Bearer ' + ghToken(), 'Content-Type': 'application/json', 'Accept': 'application/vnd.github+json' }}, body: JSON.stringify(body) }}
    );
    if (!res.ok) {{ var e = await res.json(); throw new Error(e.message || 'GitHub save failed'); }}
  }}

  async function deleteFromGitHub(filename) {{
    var sha = await ghGetFileSha(filename);
    if (!sha) throw new Error('File not found in repo');
    var apiPath = filename.split('/').map(encodeURIComponent).join('/');
    var res = await fetch(
      'https://api.github.com/repos/' + GH_OWNER + '/' + GH_REPO + '/contents/document_md/' + apiPath,
      {{ method: 'DELETE', headers: {{ 'Authorization': 'Bearer ' + ghToken(), 'Content-Type': 'application/json', 'Accept': 'application/vnd.github+json' }}, body: JSON.stringify({{ message: 'Delete ' + filename + ' via admin panel', sha: sha, branch: GH_BRANCH }}) }}
    );
    if (!res.ok) {{ var e = await res.json(); throw new Error(e.message || 'GitHub delete failed'); }}
  }}

  function openGhModal() {{
    document.getElementById('ghModal').classList.add('open');
    setTimeout(function() {{ document.getElementById('ghTokenInput').focus(); }}, 50);
  }}

  function closeGhModal(e) {{
    if (!e || e.target === document.getElementById('ghModal')) {{
      document.getElementById('ghModal').classList.remove('open');
    }}
  }}

  async function connectGitHub() {{
    var token = document.getElementById('ghTokenInput').value.trim();
    if (!token) {{ alert('Enter a token.'); return; }}
    try {{
      var res = await fetch('https://api.github.com/repos/' + GH_OWNER + '/' + GH_REPO,
        {{ headers: {{ 'Authorization': 'Bearer ' + token }} }});
      if (!res.ok) throw new Error('Invalid token or no repo access (status ' + res.status + ')');
      sessionStorage.setItem('gh-token', token);
      document.getElementById('ghTokenInput').value = '';
      closeGhModal();
      updateGhStatus(true);
    }} catch(e) {{ alert('Connection failed: ' + e.message); }}
  }}

  function updateGhStatus(connected) {{
    var btn = document.getElementById('adminGhBtn');
    btn.textContent = connected ? '✓ GitHub' : '🔗 GitHub';
    btn.classList.toggle('connected', connected);
    setStatus(connected
      ? '✓ GitHub connected — edits commit directly to the repo and rebuild automatically.'
      : 'Connect GitHub to save directly, or use Local Folder / download fallback.', connected);
  }}

  function showRebuildBanner(viaGitHub) {{
    var b = document.getElementById('rebuildBanner');
    b.querySelector('span.rebuild-msg').innerHTML = viaGitHub
      ? 'Pushed to GitHub — site rebuilding automatically (~30 s).'
      : 'Saved. Run: <code>python build_documents.py &amp;&amp; git push</code> to publish.';
    b.classList.add('show');
  }}

  function toggleAdmin() {{
    if (document.body.classList.contains('admin-mode')) {{
      document.body.classList.remove('admin-mode');
      document.getElementById('adminToggleBtn').classList.remove('active');
      sessionStorage.removeItem('rn-admin');
    }} else {{
      if (sessionStorage.getItem('rn-admin') === '1') {{
        enableAdmin();
      }} else {{
        document.getElementById('pwdModal').classList.add('open');
        setTimeout(function() {{ document.getElementById('adminPwd').focus(); }}, 50);
      }}
    }}
  }}

  function enableAdmin() {{
    document.body.classList.add('admin-mode');
    document.getElementById('adminToggleBtn').classList.add('active');
  }}

  function checkPassword() {{
    var pwd = document.getElementById('adminPwd').value;
    if (pwd === '1812') {{
      sessionStorage.setItem('rn-admin', '1');
      document.getElementById('adminPwd').value = '';
      document.getElementById('pwdModal').classList.remove('open');
      enableAdmin();
    }} else {{
      document.getElementById('adminPwd').value = '';
      document.getElementById('adminPwd').placeholder = 'Wrong password — try again';
      document.getElementById('adminPwd').focus();
    }}
  }}

  function closePwdModal(e) {{
    if (!e || e.target === document.getElementById('pwdModal')) {{
      document.getElementById('pwdModal').classList.remove('open');
      document.getElementById('adminPwd').value = '';
    }}
  }}

  document.addEventListener('keydown', function(e) {{
    if (e.shiftKey && e.key === 'A') toggleAdmin();
  }});

  async function pickFolder() {{
    if (!window.showDirectoryPicker) {{
      setStatus('File System Access API not supported — use Chrome or Edge.', false);
      return;
    }}
    try {{
      setStatus('Opening folder picker — navigate to your document_md/ folder and click Select Folder…', false);
      dirHandle = await window.showDirectoryPicker({{ mode: 'readwrite' }});
      setStatus('✓ Folder ready: ' + dirHandle.name + ' — you can now Edit or Delete documents.', true);
    }} catch(e) {{
      if (e.name !== 'AbortError') setStatus('Could not open folder: ' + e.message, false);
      else setStatus('No folder selected — click Pick Folder to begin.', false);
    }}
  }}

  function setStatus(msg, ok) {{
    var el = document.getElementById('adminStatus');
    el.textContent = msg;
    el.className = 'admin-status ' + (ok ? 'ready' : 'warn');
  }}

  function nudgePickFolder() {{
    var btn = document.querySelector('.admin-pick-btn');
    if (!btn) return;
    btn.classList.remove('nudge');
    void btn.offsetWidth; // force reflow to restart animation
    btn.classList.add('nudge');
    btn.addEventListener('animationend', function() {{ btn.classList.remove('nudge'); }}, {{ once: true }});
    setStatus('Pick the document_md/ folder first, then click Edit again.', false);
    document.querySelector('.admin-bar').scrollIntoView({{ behavior: 'smooth', block: 'nearest' }});
  }}

  // ── Upload ──
  function uploadDocs() {{
    var input = document.getElementById('uploadInput');
    input.value = '';
    input.onchange = async function(e) {{
      var files = Array.from(e.target.files);
      if (!files.length) return;
      var saved = [], failed = [];
      for (var f of files) {{
        var content = await f.text();
        var filename = f.name;
        if (ghToken()) {{
          try {{
            await saveToGitHub(filename, content);
            saved.push(filename);
          }} catch(err) {{ failed.push(filename + ' (' + err.message + ')'); }}
        }} else if (dirHandle) {{
          try {{
            var fh = await dirHandle.getFileHandle(filename, {{ create: true }});
            var w = await fh.createWritable(); await w.write(content); await w.close();
            saved.push(filename);
          }} catch(err) {{ failed.push(filename + ' (' + err.message + ')'); }}
        }} else {{
          var blob = new Blob([content], {{ type: 'text/markdown' }});
          var url = URL.createObjectURL(blob);
          var a = document.createElement('a'); a.href = url; a.download = filename; a.click();
          URL.revokeObjectURL(url);
          saved.push(filename);
        }}
        addDocSection(filename, content);
      }}
      var msg = saved.length ? 'Uploaded: ' + saved.join(', ') : '';
      if (failed.length) msg += (msg ? ' | Failed: ' : 'Failed: ') + failed.join(', ');
      setStatus(msg, !failed.length);
      showRebuildBanner(!!ghToken());
    }};
    input.click();
  }}

  function addDocSection(filename, content) {{
    var slug = filename.replace(/\\.md$/, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'doc';
    var anchor = 'doc-' + slug;
    var rawB64 = btoa(unescape(encodeURIComponent(content)));
    var bodyHtml = window.marked ? marked.parse(content) : '<pre>' + content.replace(/</g,'&lt;') + '</pre>';
    var today = new Date().toLocaleDateString('en-GB', {{ day:'2-digit', month:'short', year:'numeric' }});

    var section = document.createElement('section');
    section.className = 'doc-section';
    section.id = anchor;
    section.setAttribute('data-filename', filename);
    section.setAttribute('data-raw', rawB64);
    section.innerHTML =
      '<header class="doc-header">' +
      '<span class="doc-file">' + filename + '</span>' +
      '<span class="doc-title">' + filename + '</span>' +
      '<span class="doc-meta">updated ' + today + '</span>' +
      '<div class="admin-only doc-admin-actions" style="display:flex">' +
      '<button class="doc-edit-btn" onclick="editDoc(this)" data-filename="' + filename + '" title="Edit">✎ Edit</button>' +
      '<button class="doc-del-btn" onclick="deleteDoc(this)" data-filename="' + filename + '" title="Delete">✕ Delete</button>' +
      '</div></header>' +
      '<div class="doc-body">' + bodyHtml + '</div>';

    section.querySelectorAll('pre code').forEach(function(el) {{
      try {{ hljs.highlightElement(el); }} catch(ignore) {{}}
    }});

    document.querySelector('.docs').appendChild(section);

    var toc = document.querySelector('.toc');
    var newBtn = toc.querySelector('.toc-new-btn');
    var link = document.createElement('a');
    link.className = 'toc-link';
    link.href = '#' + anchor;
    link.innerHTML = '<span class="toc-name">' + filename + '</span>';
    toc.insertBefore(link, newBtn || null);

    section.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
  }}

  function openNewModal() {{
    document.getElementById('newFilename').value = '';
    document.getElementById('newContent').value = '';
    document.getElementById('newDocModal').classList.add('open');
    setTimeout(function() {{ document.getElementById('newFilename').focus(); }}, 50);
  }}

  function closeNewModal(e) {{
    if (!e || e.target === document.getElementById('newDocModal')) {{
      document.getElementById('newDocModal').classList.remove('open');
    }}
  }}

  async function saveNewDoc() {{
    var nameRaw = document.getElementById('newFilename').value.trim();
    var content = document.getElementById('newContent').value;
    if (!nameRaw) {{ alert('Enter a filename.'); return; }}
    var filename = nameRaw.replace(/\\.md$/, '') + '.md';

    if (ghToken()) {{
      try {{
        await saveToGitHub(filename, content);
        addDocSection(filename, content);
        closeNewModal();
        setStatus('Committed: ' + filename, true);
        showRebuildBanner(true);
      }} catch(e) {{ alert('GitHub save failed: ' + e.message); }}
    }} else if (dirHandle) {{
      try {{
        var fh = await dirHandle.getFileHandle(filename, {{ create: true }});
        var w = await fh.createWritable(); await w.write(content); await w.close();
        addDocSection(filename, content);
        closeNewModal();
        setStatus('Saved: ' + filename, true);
        showRebuildBanner(false);
      }} catch(e) {{ alert('Save failed: ' + e.message); }}
    }} else {{
      var blob = new Blob([content], {{ type: 'text/markdown' }});
      var url = URL.createObjectURL(blob);
      var a = document.createElement('a'); a.href = url; a.download = filename; a.click();
      URL.revokeObjectURL(url);
      addDocSection(filename, content);
      closeNewModal();
      showRebuildBanner(false);
    }}
  }}

  function deleteDoc(btn) {{
    pendingDelBtn = btn;
    var filename = btn.getAttribute('data-filename');
    document.getElementById('delFilename').textContent = filename;
    document.getElementById('delDocModal').classList.add('open');
  }}

  function closeDelModal(e) {{
    if (!e || e.target === document.getElementById('delDocModal')) {{
      document.getElementById('delDocModal').classList.remove('open');
      pendingDelBtn = null;
    }}
  }}

  async function confirmDelete() {{
    if (!pendingDelBtn) return;
    var filename = pendingDelBtn.getAttribute('data-filename');

    if (ghToken()) {{
      try {{
        await deleteFromGitHub(filename);
        var section = pendingDelBtn.closest('.doc-section');
        if (section) section.remove();
        closeDelModal();
        setStatus('Deleted: ' + filename, true);
        showRebuildBanner(true);
      }} catch(e) {{ alert('GitHub delete failed: ' + e.message); }}
    }} else if (dirHandle) {{
      try {{
        await dirHandle.removeEntry(filename);
        var section = pendingDelBtn.closest('.doc-section');
        if (section) section.remove();
        closeDelModal();
        setStatus('Deleted: ' + filename, true);
        showRebuildBanner(false);
      }} catch(e) {{ alert('Delete failed: ' + e.message); }}
    }} else {{
      closeDelModal();
      alert('Connect GitHub (🔗 GitHub button) or pick a Local Folder to delete files.');
    }}
  }}

  // ── Edit ──
  var editingOriginalFilename = null;
  var editingSection = null;

  function decodeRaw(b64) {{
    try {{
      var bin = atob(b64);
      var bytes = new Uint8Array(bin.length);
      for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
      return new TextDecoder('utf-8').decode(bytes);
    }} catch(e) {{ return ''; }}
  }}

  function editDoc(btn) {{
    var section = btn.closest('.doc-section');
    var filename = btn.getAttribute('data-filename');
    var rawB64 = section.getAttribute('data-raw') || '';
    var content = rawB64 ? decodeRaw(rawB64) : '';
    editingOriginalFilename = filename;
    editingSection = section;
    document.getElementById('editFilename').value = filename.replace(/\\.md$/, '');
    document.getElementById('editContent').value = content;
    document.getElementById('editDocModal').classList.add('open');
    setTimeout(function() {{ document.getElementById('editContent').focus(); }}, 50);
  }}

  function closeEditModal(e) {{
    if (!e || e.target === document.getElementById('editDocModal')) {{
      document.getElementById('editDocModal').classList.remove('open');
      editingOriginalFilename = null;
      editingSection = null;
    }}
  }}

  function liveUpdateSection(filename, content) {{
    var lookupName = editingOriginalFilename || filename;
    var section = editingSection || document.querySelector('.doc-section[data-filename="' + lookupName + '"]');
    if (!section) return;
    var newB64 = btoa(unescape(encodeURIComponent(content)));
    section.setAttribute('data-raw', newB64);
    section.setAttribute('data-filename', filename);
    var fileTag = section.querySelector('.doc-file');
    if (fileTag) fileTag.textContent = filename;
    var bodyDiv = section.querySelector('.doc-body');
    if (bodyDiv && window.marked) {{
      bodyDiv.innerHTML = marked.parse(content);
      bodyDiv.querySelectorAll('pre code').forEach(function(el) {{
        try {{ hljs.highlightElement(el); }} catch(ignore) {{}}
      }});
    }}
    section.querySelectorAll('[data-filename]').forEach(function(el) {{
      el.setAttribute('data-filename', filename);
      if (el.title) el.title = el.title.replace(lookupName, filename);
    }});
  }}

  async function saveEditDoc() {{
    var nameRaw = document.getElementById('editFilename').value.trim();
    var content = document.getElementById('editContent').value;
    if (!nameRaw) {{ alert('Enter a filename.'); return; }}
    var filename = nameRaw.replace(/\\.md$/, '') + '.md';

    if (ghToken()) {{
      try {{
        if (editingOriginalFilename && filename !== editingOriginalFilename) {{
          try {{ await deleteFromGitHub(editingOriginalFilename); }} catch(e) {{}}
        }}
        await saveToGitHub(filename, content);
        liveUpdateSection(filename, content);
        closeEditModal();
        setStatus('Committed: ' + filename, true);
        showRebuildBanner(true);
      }} catch(e) {{ alert('GitHub save failed: ' + e.message); }}
    }} else if (dirHandle) {{
      try {{
        if (editingOriginalFilename && filename !== editingOriginalFilename) {{
          try {{ await dirHandle.removeEntry(editingOriginalFilename); }} catch(e) {{}}
        }}
        var fh = await dirHandle.getFileHandle(filename, {{ create: true }});
        var w = await fh.createWritable(); await w.write(content); await w.close();
        liveUpdateSection(filename, content);
        closeEditModal();
        setStatus('Saved: ' + filename, true);
        showRebuildBanner(false);
      }} catch(e) {{ alert('Save failed: ' + e.message); }}
    }} else {{
      var blob = new Blob([content], {{ type: 'text/markdown' }});
      var url = URL.createObjectURL(blob);
      var a = document.createElement('a'); a.href = url; a.download = filename; a.click();
      URL.revokeObjectURL(url);
      liveUpdateSection(filename, content);
      closeEditModal();
      showRebuildBanner(false);
    }}
  }}

  // Close any open modal on Escape; Enter submits password/github modals
  document.addEventListener('keydown', function(e) {{
    if (e.key === 'Escape') {{
      closeNewModal(); closeDelModal(); closeEditModal(); closePwdModal(); closeGhModal();
    }}
    if (e.key === 'Enter' && document.getElementById('pwdModal').classList.contains('open')) {{
      checkPassword();
    }}
    if (e.key === 'Enter' && document.getElementById('ghModal').classList.contains('open')) {{
      connectGitHub();
    }}
  }});

  // Restore GitHub connection from sessionStorage on page load
  if (ghToken()) updateGhStatus(true);
</script>
</body>
</html>
"""
    OUTPUT.write_text(page, encoding="utf-8")
    print(f"Built {OUTPUT.name} with {total} documents:")
    for _, files in [(None, root_files)] + [(d, fs) for d, fs in dir_data]:
        for f in files:
            print(f"  - {f.name}")


if __name__ == "__main__":
    build()
