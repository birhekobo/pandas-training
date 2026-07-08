// ============================================================
// Pandas Training Course — Professional Book Template
// ============================================================

#import "../common.typ": *

// --- Page Setup ---
#set page(
  paper: "a4",
  margin: (top: 2cm, bottom: 2cm, left: 2cm, right: 2cm),
  numbering: "1",
  number-align: center,
  header: context {
    if counter(page).get() > 1 {
      let chap = counter(heading).get().filter(h => h.level == 1).at(0, default: ("",))
      align(right, text(size: 0.7em, fill: luma(120), chap.at(0, default: "")))
    }
  },
  footer: context {
    if counter(page).get() > 1 {
      align(center, text(size: 0.7em, fill: luma(120), counter(page).display()))
    }
  },
)

// --- Fonts ---
#set text(
  font: ("Liberation Serif", "Times New Roman", "Georgia"),
  size: 10pt,
  lang: "en",
)

#set par(justify: true, leading: 0.65em, first-line-indent: 1.5em)

// --- Raw / Code Block Styling ---
#set raw(tab-size: 2)

// ============================================================
// Figures & Tables
// ============================================================

#set table(
  stroke: 0.5pt + black,
  align: center,
  inset: 6pt,
)

#let section-counter = counter("section")

// ============================================================
// Heading Styles
// ============================================================

#set heading(numbering: "1.1")

/// Chapter (level-1) heading — large, coloured, with top rule
#show heading.where(level: 1): it => {
  v(2cm)
  block(
    width: 100%,
    stroke: (top: 3pt + primary-color),
    inset: (top: 12pt, bottom: 4pt),
  )[#text(
    size: 20pt,
    fill: primary-color,
    weight: "bold",
    it.body,
  )]
  v(-0.4em)
}

/// Section (level-2) heading
#show heading.where(level: 2): it => {
  v(1.2em)
  text(
    size: 14pt,
    fill: primary-color,
    weight: "bold",
    it.body,
  )
  v(-0.3em)
}

/// Sub-section (level-3) heading
#show heading.where(level: 3): it => {
  v(0.8em)
  text(
    size: 11pt,
    fill: accent-color,
    weight: "bold",
    it.body,
  )
  v(-0.2em)
}

/// Sub-sub-section (level-4)
#show heading.where(level: 4): it => {
  v(0.5em)
  text(
    size: 10.5pt,
    fill: rgb("#555555"),
    weight: "bold",
    it.body,
  )
}

// ============================================================
// Cover Page
// ============================================================

#let cover-page(title, subtitle, author, date, version) = {
  page(
    paper: "a4",
    margin: (top: 0cm, bottom: 0cm, left: 0cm, right: 0cm),
    header: none,
    footer: none,
    numbering: none,
  )[
    #block(
      width: 100%,
      height: 100%,
      fill: primary-color,
    )[
      #v(8cm)
      #align(center)[
        #text(size: 36pt, fill: white, weight: "bold", title)
        #v(0.6cm)
        #text(size: 16pt, fill: rgb("#d5dbdb"), weight: "regular", subtitle)
        #v(1.5cm)
        #text(size: 24pt, fill: accent-color, weight: "bold", author)
        #v(0.4cm)
        #text(size: 12pt, fill: rgb("#aab7b8"), "Version " + version + "  •  " + date)
        #v(1cm)
        #block(
          width: 40%,
          stroke: (top: 2pt + accent-color),
          inset: (top: 8pt),
        )[
          #align(center)[#text(size: 9pt, fill: rgb("#bdc3c7"))[
            *Pandas* — the Python Data Analysis Library
          ]]
        ]
      ]
    ]
  ]
}

// ============================================================
// Copyright Page
// ============================================================

#let copyright-page() = {
  page[
    #v(4cm)
    #align(center)[
      #text(size: 10pt, fill: medium-gray)[
        Copyright © 2026 Birhanu Asmerom \
        All rights reserved.

        #v(1cm)

        No part of this publication may be reproduced, \
        distributed, or transmitted in any form or by any \
        means, including photocopying, recording, or other \
        electronic or mechanical methods, without the prior \
        written permission of the publisher.

        #v(1cm)

        Python and the Python logo are trademarks of the \
        Python Software Foundation. Pandas and the pandas \
        logo are trademarks of NumFOCUS, Inc.

        #v(1.5cm)

        *First Edition, 2026*
      ]
    ]
  ]
}

// ============================================================
// Table of Contents
// ============================================================

#let table-of-contents() = {
  page[
    #set heading(numbering: none)
    #text(size: 22pt, fill: primary-color, weight: "bold", "Contents")
    #v(0.6cm)
    #block(stroke: (bottom: 1pt + primary-color), width: 100%, height: 0pt)
    #v(0.6cm)
    #show heading: it => it
    #outline(
      indent: auto,
      depth: 2,
    )
  ]
}

// ============================================================
// Main project show rule
// ============================================================

#let project(
  title: "",
  subtitle: "",
  author: "",
  date: "",
  version: "",
  body,
) = {
  // Cover
  cover-page(title, subtitle, author, date, version)
  // Copyright
  copyright-page()
  // TOC
  table-of-contents()
  // Body
  body
}
