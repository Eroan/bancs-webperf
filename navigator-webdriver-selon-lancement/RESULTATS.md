# Résultats : `navigator.webdriver` dans un Chrome sans fenêtre, selon l'outil qui le lance

Série du 2026-12-13, chrome-launcher 1.2.3, Playwright 1.65.0.

Témoin : conforme.

| Lancement | Navigateur | `navigator.webdriver` | Fenêtre (`outerWidth` × `outerHeight`) | `visibilityState` |
|---|---|---|---|---|
| chrome-launcher, --headless=new | HeadlessChrome/158.0.0.0 | vrai | 756 × 556 | visible |
| chrome-launcher, --headless=new --disable-blink-features=AutomationControlled | HeadlessChrome/158.0.0.0 | faux | 756 × 556 | visible |
| Playwright, Chrome installé, sans fenêtre | HeadlessChrome/159.0.0.0 | vrai | 1280 × 720 | visible |
