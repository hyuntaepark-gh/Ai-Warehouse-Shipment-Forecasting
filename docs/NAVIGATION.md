# AI Warehouse Shipment Forecasting — research navigation

The 13 stable route keys remain in `navigation.py`; visible groups are Capstone Research and Advanced Research. Native sidebar buttons and the validated `page` query parameter share one route state. Examples: `?page=overview`, `?page=demand-trends`, `?page=forecast-horizons`. Invalid/repeated identifiers safely select Overview. A query value is never used as a filename.

Sidebar selection and Overview links update the URL. Refresh and back/forward were validated locally. Filter widget state remains session-specific; shared URLs encode only the destination page. Native responsive sidebar controls are retained. Mobile capture verifies the menu is closed before checking content visibility.

Overview’s Complete research record is a depth selector within its existing route. Secondary selectors defer plotting; evidence expanders do not defer Python execution. All original pages remain accessible. See [platform architecture](RESEARCH_PLATFORM.md).

The sidebar uses the full official brand, an original SVG mark and consistent original line icons. Compact rows retain full route labels and contextual help. Native collapse/expand controls remain available; the longer brand wraps in its own fixed-width region. Research repository and disclosure information are real links/text, not decorative buttons.
