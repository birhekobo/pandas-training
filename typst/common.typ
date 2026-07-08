// ============================================================
// Shared Variables & Helpers for Pandas Training Course
// ============================================================

// --- Colors ---
#let primary-color = rgb("#1a5276")
#let accent-color   = rgb("#e67e22")
#let code-bg        = rgb("#f5f5f5")
#let note-bg        = rgb("#d4efdf")
#let note-border    = rgb("#1e8449")
#let warning-bg     = rgb("#fdebd0")
#let warning-border = rgb("#d35400")
#let tip-bg         = rgb("#d6eaf8")
#let tip-border     = rgb("#2980b9")
#let light-gray     = luma(240)
#let medium-gray    = luma(160)

/// Highlighted code block (pass content with fenced code block)
#let codeblock(body) = {
  block(
    width: 100%,
    inset: 8pt,
    fill: code-bg,
    radius: 4pt,
    stroke: 0.5pt + luma(200),
  )[#body]
}

/// Inline code
#let ic(body) = raw(body)

// ============================================================
// Call-out Boxes
// ============================================================

/// Note box — green
#let note(body) = {
  v(0.5em)
  block(
    width: 100%,
    inset: (top: 6pt, bottom: 6pt, left: 10pt, right: 8pt),
    fill: note-bg,
    stroke: (left: 4pt + note-border),
    radius: 2pt,
  )[{
    set text(fill: note-border, weight: "bold", size: 9pt)
    "📌 Note: "
    set text(fill: black, weight: "regular", size: 9.5pt)
    body
  }]
  v(0.5em)
}

/// Warning box — orange
#let warning(body) = {
  v(0.5em)
  block(
    width: 100%,
    inset: (top: 6pt, bottom: 6pt, left: 10pt, right: 8pt),
    fill: warning-bg,
    stroke: (left: 4pt + warning-border),
    radius: 2pt,
  )[{
    set text(fill: warning-border, weight: "bold", size: 9pt)
    "⚠️ Warning: "
    set text(fill: black, weight: "regular", size: 9.5pt)
    body
  }]
  v(0.5em)
}

/// Tip box — blue
#let tip(body) = {
  v(0.5em)
  block(
    width: 100%,
    inset: (top: 6pt, bottom: 6pt, left: 10pt, right: 8pt),
    fill: tip-bg,
    stroke: (left: 4pt + tip-border),
    radius: 2pt,
  )[{
    set text(fill: tip-border, weight: "bold", size: 9pt)
    "💡 Tip: "
    set text(fill: black, weight: "regular", size: 9.5pt)
    body
  }]
  v(0.5em)
}

// ============================================================
// Index helpers
// ============================================================

#let index-entry(term) = {
  metadata((type: "index", term: term))
  []
}
