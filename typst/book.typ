// ============================================================
// Pandas Training Course — Main Book File
// ============================================================

#import "templates/template.typ": *

#show: project.with(
  title: "Pandas Training Course",
  subtitle: "A Comprehensive 40-Day Bootcamp for Data Analysis",
  author: "Birhanu Asmerom",
  date: "2026",
  version: "1.0.0",
)

// ============================================================
// Front Matter
// ============================================================
#include "modules/00_frontmatter.typ"

// ============================================================
// Part I — Foundations
// ============================================================
#include "modules/01_introduction.typ"
#include "modules/02_python_refresher.typ"
#include "modules/03_jupyter_notebook.typ"

// ============================================================
// Part II — Core Pandas
// ============================================================
#include "modules/04_intro_pandas.typ"
#include "modules/05_reading_data.typ"
#include "modules/06_data_inspection.typ"
#include "modules/07_data_cleaning.typ"
#include "modules/08_data_manipulation.typ"
#include "modules/09_aggregation.typ"
#include "modules/10_merge_join.typ"

// ============================================================
// Part III — Advanced Topics
// ============================================================
#include "modules/11_time_series.typ"
#include "modules/12_visualization.typ"
#include "modules/13_advanced_pandas.typ"

// ============================================================
// Part IV — Applied
// ============================================================
#include "modules/14_projects.typ"
#include "modules/15_exercises.typ"
#include "modules/16_capstone.typ"

// ============================================================
// Back Matter
// ============================================================
#include "modules/99_backmatter.typ"
