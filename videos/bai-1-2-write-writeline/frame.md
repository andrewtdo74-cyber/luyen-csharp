---
version: alpha
name: Luyện C# — Sổ luyện tập (frame layer)
description: >
  Video-first companion to the "Luyện C#" dashboard. A self-study practice notebook printed on white paper:
  calm, clear, never loud. White ruled-notebook canvas, one near-black ink, safety yellow #ffe600 used for
  exactly one job at a time (highlighter swash, space marker, active border, the "pen" cursor), Hanken Grotesk
  for words and JetBrains Mono for code, code shown in a dark Rider-style editor window.
unit: the frame — 1920×1080
principle: atoms are sacred · composition is free · every word and code line comes from the script

colors:
  paper: "#ffffff"
  ink: "#141413"
  muted: "#5d5d58"
  plane: "#ecece8"
  plane-2: "#d8d8d4"
  line: "#d2d2cc"
  accent: "#ffe600"
  accent-ink: "#141413"
  ok: "#1d7a3c"
  bad: "#b42318"
  # Rider-style dark editor
  ide-bg: "#1e1f22"
  ide-chrome: "#2b2d30"
  ide-border: "#393b40"
  ide-text: "#bcbec4"
  ide-gutter: "#6f737a"
  ide-keyword: "#cf8e6d"
  ide-string: "#6aab73"
  ide-method: "#56a8f5"
  ide-comment: "#7a7e85"
  ide-run: "#5fb865"
  # console-as-paper output panel
  console-bg: "#f5f5f2"

typography:
  display:  { fontFamily: "Hanken Grotesk", px: 112, weight: 700, lineHeight: 1.04, tracking: "-0.02em", color: "ink" }
  headline: { fontFamily: "Hanken Grotesk", px: 72,  weight: 700, lineHeight: 1.1,  tracking: "-0.01em" }
  title:    { fontFamily: "Hanken Grotesk", px: 52,  weight: 700, lineHeight: 1.15 }
  body:     { fontFamily: "Hanken Grotesk", px: 36,  weight: 500, lineHeight: 1.4 }
  label:    { fontFamily: "Hanken Grotesk", px: 26,  weight: 600, lineHeight: 1.3, color: "muted" }
  kicker:   { fontFamily: "JetBrains Mono", px: 22,  weight: 700, tracking: "0.08em", upper: true, color: "muted" }
  code:     { fontFamily: "JetBrains Mono", px: 44,  weight: 400, lineHeight: 1.55 }
  code-sm:  { fontFamily: "JetBrains Mono", px: 32,  weight: 400, lineHeight: 1.5 }
  output:   { fontFamily: "JetBrains Mono", px: 52,  weight: 700, lineHeight: 1.5, color: "ink" }

spacing:
  pad-edge: "96px"
  gap-region: "56px"
  radius-card: "14px"
  radius-window: "16px"

components:
  notebook-canvas:
    background: "{colors.paper} with 2px {colors.plane} ruled lines every 72px and one 3px {colors.accent} margin rule at x=72"
    description: "The persistent page. Lives on the root composition so it never cuts between scenes."
  chrome:
    brand: "30→44px black rounded square with 'C#' in JetBrains Mono 700 on paper + 'Luyện C#' Hanken 700 — top-left"
    lesson: "'Level 1 · Bài 2' kicker — top-right"
    rail: "12 thin segments along the bottom edge, current one {colors.ink} with its stage name above it"
  highlighter:
    background: "{colors.accent} swash behind {colors.ink} text, slightly taller than x-height, drawn left→right"
    description: "THE accent move. Yellow is never a text colour on paper."
  code-window:
    background: "{colors.ide-bg}"
    chrome: "{colors.ide-chrome} tab bar with a 'Program.cs' tab, gutter line numbers in {colors.ide-gutter}"
    rounded: "{spacing.radius-window}"
    shadow: "0 30px 60px rgba(20,20,19,.22), 0 0 0 2px {colors.ink}"
    activeLine: "rgba(255,230,0,.10) band + 6px {colors.accent} gutter bar; inactive lines at 35% opacity"
  console-paper:
    background: "{colors.console-bg}, 3px {colors.ink} border, ruled lines with 'dòng 1/2/3' numbers in {colors.muted}"
    pen: "the 'cây bút': 0.62em-wide {colors.accent} block with 3px {colors.ink} outline, blinking 1Hz"
  space-marker:
    background: "{colors.accent} box exactly one mono cell wide with 'dấu cách' label beneath"
  card:
    border: "3px solid {colors.ink}"
    rounded: "{spacing.radius-card}"
    active: "border turns {colors.accent} 6px with ink outline"
  error-mark:
    color: "{colors.bad}"
    description: "short diagonal slash / squiggle; used only for wrong results and Rider errors"
---

## Voice

Bình tĩnh, rõ ràng, không ồn ào — một cuốn sổ bài tập. Mỗi khung hình làm đúng một việc dạy học; mắt người
xem luôn có một điểm vàng để nhìn.

## Do

- Đặt code trong khung editor tối kiểu Rider; output trong "trang giấy console" sáng.
- Dùng vàng như bút dạ: dải tô sau chữ đen, ô dấu cách, viền thẻ đang nói, cây bút.
- Chữ trên màn hình tiếng Việt có dấu; code và output không dấu, đúng như dashboard.
- Chữ đủ lớn để đọc trên YouTube: thân chữ ≥ 32px, code ≥ 32px.

## Don't

- Không dùng vàng làm màu chữ trên nền trắng.
- Không gradient, không neon, không hiệu ứng ồn ào; chuyển động phục vụ việc giảng.
- Không logo JetBrains; Rider được mô phỏng bằng HTML.
