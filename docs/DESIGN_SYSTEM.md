# Research UI design system

`research_ui.py` owns the navy/teal/gray palette, warning semantics, model/warehouse colors, responsive KPI grid, chart typography, labeled evidence tables and disclosure text. Pages share a concise header/purpose/status pattern. The default Overview has no promotional hero.

Custom layout uses owned HTML and public `st-key` container classes. Streamlit controls provide native sidebar collapse, selectors and interaction. Wide tables have keyboard-focusable scroll regions. Color is paired with labels and status text. Chart source data are preserved while typography, legends, margins and colors are standardized.

Three or four context-specific KPIs appear when supported. Methodology pages do not invent numerical KPIs. Small viewports wrap the grid. Detail selectors and labeled expanders preserve access to sources and unfavorable findings; restricted series are not reconstructed.

Actual before/after captures cover all 13 pages at 1440, 768 and 390px. Redesigned pages were also checked at 1920, 1280 and 360px. These are browser viewport emulations, not physical-device or full assistive-technology certification. See the [refinement report](../reports/research_dashboard_refinement_report.md).
