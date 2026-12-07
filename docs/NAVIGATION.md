# Research navigation

`navigation.py` defines 13 stable internal routes and their display labels. Capstone Research appears first with eight pages; Advanced Research contains five. The default remains Capstone Overview (`Executive Overview` internally). Display labels do not alter frozen legacy publication-contract names; the old `Overview` contract remains unchanged.

The native sidebar buttons call `navigate`, which validates the route and stores `navigation`, `last_warehouse_route` and `last_research_route` in session state. The active row and current-page text reflect that state. The two return-to-track controls restore the last visited page in that track. A direct route render also records track memory. Back buttons and landing-page explore buttons use the same callback.

Reading and navigation contains the full-page reading toggle. It changes scrolling CSS only. Project documentation and repository links point to the verified existing GitHub repository. Mobile navigation uses the native expand/collapse control; neither route identity nor release permission is controlled by CSS.

The existing navigation redesign and QA documents are historical records. Current automated regressions cover all routes, track memory, back navigation and reading mode; the implementation report records current browser coverage.
