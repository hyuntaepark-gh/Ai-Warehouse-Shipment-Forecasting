# Public research design system

The current public app uses `platform_theme.py` and `report_components.py`. Older `design_system.py` is retained for source provenance and is outside the public runtime.

Shared tokens define ink (#20334f), muted text (#52647a), accent (#167d8d), canvas (#f4f6fa), surface, borders, status colors, typography, spacing and radii. Public legacy CSS maps common semantic colors to these tokens. Cards use restrained borders, a consistent accent and no decorative shadows. The first screen prioritizes verified findings and labels each evaluation setting.

Model colors are stable across applicable charts: naive gray, seasonal-naive amber, XGBoost teal, Random Forest blue, TimesFM green and statistical families purple. Warehouse colors are stable for A, C, J and S in relevant EDA charts. Text, trace names, data labels and hover text convey identity as well as color. Alert and interval categories retain semantic status colors. Palette changes never alter trace arrays or axes.

Tables use semantic headers, tabular numerals, right-aligned numeric cells and keyboard-focusable scroll regions. Public strings are escaped. Source precision and units are preserved; unavailable data is labeled. Plotly supports hover, legend filtering and zoom/reset; image export, lasso and selection controls are removed. There are no private downloads.

The title scale is 30px desktop and 27px mobile, with 15px body text and smaller source captions. Layout uses shared spacing increments of 4px. At narrow widths, four headline cards become two columns, workflows stack, and evidence tables scroll within their containers. Mobile sidebar expansion remains native to Streamlit. The optional reading view uses document scrolling compatible with the pinned Streamlit DOM.

Focus outlines, visible labels, reduced-motion rules, semantic sections and source captions are part of the public components. Automated rendering checks do not establish full WCAG certification. Browser verification and known exceptions are recorded in the enhancement report.
