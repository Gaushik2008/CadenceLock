# CadenceLock

Keystroke timing authentication demo.

[Official challenge brief](https://geekhaven-scriptwars-2026.vercel.app/tasks/cadence-lock)

## Run locally
Open an HTTP server in the repository:
```sh
python3 -m http.server 8000
```
Visit http://localhost:8000. All application code is vanilla HTML, CSS and JavaScript; no runtime dependencies.

## Features and implementation
- Three matching samples create an average profile, persisted locally.
- Strict and normalized comparison, tolerance slider, live bars, history of five.
- Keyboard-only phrase entry blocks paste, copy, cut, repeated keys and native input mutations.

### Technical answers
1. In `app.js`'s keydown listener, five printable keys append five characters and timestamps. Two Backspaces pop both arrays twice. Shift itself is ignored; the next capital character appends one timestamp. Result: four characters, three intervals. Select-all deletion and Clear reset both arrays. Editing is intentionally end-only.
2. In `engine.js score()`, strict deviation = 100 × mean(abs(actual − expected) / max(expected, 1 ms)). A single 200 ms expected / 300 ms observed interval yields 50% similarity (50% deviation). The slider allows the maximum mean deviation; it does not change the calculated score. Normalized mode divides each sequence by its own mean.

### Limitations
Browser storage is readable and mutable; the phrase is stored as a salted SHA-256 verifier (not plaintext); this does not prevent offline guessing of weak phrases. Old plaintext profiles are removed and must be re-enrolled. This is a demonstration, not secure authentication. Never use a real password. Physical keyboard required; IME/mobile keyboard support is not guaranteed.

## Tests
```sh
node --check engine.js
node --check app.js
node test.js
```
Expanded engine tests and simulated DOM integration smoke checks passed in the development environment. A real Chromium executable was unavailable locally; physical pointer workflows, visual layout, browser console, and deployed behavior are not certified. DOM smoke checks use a simulated DOM, not a browser.

## Judge demo (60 seconds)
Click Similar cadence and Different cadence to inspect the synthetic scoring example without touching an enrolled profile. Then type a disposable 4–64-character phrase three times, verify it, and compare the retained beat bars. Change tolerance and timing mode before repeating verification.

## Verified regression coverage
61 profile lengths; invalid profile validation; simulated DOM enrollment, salt/hash persistence, verification, input reset and isolated scoring demo.

Run the optional DOM integration smoke test with Node.js and jsdom installed in the testing environment: `node dom_smoke.cjs`. This dependency is used only for tests, never by the application.

## Deployment
Import this repository into Vercel. Select **Other**, leave build command empty and serve the repository root. No environment variables. Alternatively deploy as any static HTTPS site. Open the deployed URL and manually verify the user stories; add a real screenshot or short recording and the deployed URL to this README.

## Submission status
Source implementation and local tests completed. Live deployment URL and actual screenshots are pending; no claim of final judging readiness. Verify organizer AI-assistance/disclosure rules before submitting. Implementation was AI-assisted.

Optional browser smoke script: install Playwright for Python and Chromium in your test environment (not application dependencies), start the local server, and run `python browser_smoke.py`. It captures a screenshot after interaction checks. This script is supplied but has not run successfully here because Chromium is missing.
