# Phase 7 — Visual and practical accessibility QA

Evidence reviewed December 8–9, 2026. Local QA only; no release is authorized.

## Coverage

All 13 pages at 1440, 1280, 768 and 390 pixels in Chromium 158.0.8127.108, Firefox 159.0 and Playwright WebKit 27.2: 156 route/viewport scenarios. New integrated checks passed 36 groups; retained browser suites passed 103 groups.

Checked workspace branding/titles, responsive geometry, sidebar, Ctrl+K search/no-match feedback, route history, state isolation, filter resets, chart/table interactions, loading, empty selection, HTTP 503/retry and restricted-evidence states. Exercised dialogs passed keyboard dismissal and focus restoration. No page-level overflow or semantic findings remained in tested scenarios.

## Confirmed fixes

- Clear stale evidence when browser history changes the route or analytical context.
- Add scope=col to five archived forecast headers; repeated findings across widths/engines resolved.
- Correct 45 small-text contrast failures (3.90–4.47:1) with scoped existing colors. Final 1,923 sampled text checks have minimum 4.51:1 and zero findings.
- Use supported Zod jitless validation to avoid a caught runtime-eval probe under strict CSP, preserving schema strictness.

## Limitations

The gallery provides 52 default screenshots plus relevant interaction states and the pre-fix stale-evidence example. Contrast sampling covers default desktop/mobile text, not every dynamic state or graphical mark. Narrow table scrolling is intentional.

Playwright WebKit is not actual Safari certification. Safari is unavailable on this Windows host. No installed NVDA/JAWS was available; no actual Narrator speech journey was completed. Accessibility-tree checks are not practical screen-reader testing. Real Safari/VoiceOver or NVDA, hardware touch and high-zoom testing remain release checks. No formal accessibility certification is claimed.
