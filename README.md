<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-dark.svg">
  <img src="assets/readme/hero-light.svg" width="100%" alt="Varad Shajith · AI and research engineering · Nashik, CS ’28. I build systems that refuse to lie to their users.">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/now-dark.svg">
  <img src="assets/readme/now-light.svg" width="100%" alt="Right now. Clinic system, from mock to real API. Exocortex, a local-first assistant. MockMate Gemma, offline interview coaching. PromptPilot, review before sending.">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/stack-marquee-dark.svg">
  <img src="assets/readme/stack-marquee-light.svg" width="100%" alt="My stack includes Python, FastAPI, PostgreSQL, SQLite, llama.cpp, Gemma, Flutter, React, and Chrome MV3.">
</picture>

## Selected work

<details>
<summary><strong>Clinic system</strong> · Connecting a real practice to its backend</summary>

On a three-person team, I helped move the clinic software from a mock API to the real backend. I also worked on backups that the server can encrypt and an offline key-holder can restore.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/clinic-dark.svg">
  <img src="assets/readme/clinic-light.svg" width="100%" alt="The backup job writes encrypted data. Either of two offline key-holders can restore it.">
</picture>

</details>

<details>
<summary><strong>Exocortex</strong> · A personal assistant that runs on my own hub</summary>

I’m building a local-first assistant I can reach from my phone. My laptop hosts the hub, with SQLite for structured data and a Markdown vault for documents.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hub-dark.svg">
  <img src="assets/readme/hub-light.svg" width="610" alt="A phone reaches the hub over Tailscale. The hub uses SQLite and a Markdown vault.">
</picture>

</details>

<details>
<summary><strong>MockMate Gemma</strong> · An interview coach on a 6 GB GPU</summary>

On a four-person team, I led architecture and model integration. I worked on how the coach grades a spoken answer and remembers a weak one for the next session. A missing topic field once kept every weak answer out of memory. Our regression check exercises the same save rule the app uses.

In one recorded grading run, the same answer scored **65, 75, then 75**. The hardware measurements and replay are below. [Repository](https://github.com/varadshajith/mockmate-gemma) · [Grading log](https://github.com/varadshajith/mockmate-gemma/blob/d091caf/testing/results_t2_final.txt) · [Memory change](https://github.com/varadshajith/mockmate-gemma/commit/bbc5532)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/mockmate-dark.svg">
  <img src="assets/readme/mockmate-light.svg" width="100%" alt="MockMate’s offline audio pipeline, replayed grading results and RTX 4050 Mobile measurements. A 30-second clip took 2.3 seconds to transcribe.">
</picture>

</details>

<details>
<summary><strong>PromptPilot</strong> · Rewrite a prompt and keep the final say</summary>

I built a Chrome extension that puts a suggested rewrite beside the original draft. The validator checks for empty, oversized, or instruction-like output. If the check fails, the original stays in the editor. You choose what to send. [Repository](https://github.com/varadshajith/PromptPilot) · [Validator](https://github.com/varadshajith/PromptPilot/blob/main/src/rewriteValidator.mjs)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/rewrite-dark.svg">
  <img src="assets/readme/rewrite-light.svg" width="404" alt="An animated draft, validation checks and a send control that stays with the writer.">
</picture>

</details>

### More work

- [Recall Telegram Bot](https://github.com/varadshajith/recall_telegram_bot) · I moved voice-note processing into a background worker that turns recordings into briefs.
- [Movie Recommendation · Reel](https://github.com/varadshajith/movie-recommendation) · For this course project, I built separate taste profiles so a TV swipe only changes TV recommendations.
- [This profile](https://github.com/varadshajith/varadshajith) · Paired SVG illustrations and a GitHub Actions feed of public changes.

<details>
<summary>Engineering notebook · Foreman, review notes and earlier projects</summary>

**Foreman** gives each coding worker an isolated worktree. The first patch that applies, compiles and passes the task’s verification command wins. The original scaffold recorded 19 tests with mock workers. That result covers the mock tournament.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/foreman-dark.svg">
  <img src="assets/readme/foreman-light.svg" width="100%" alt="An illustrated mock tournament. Workers race through patch, compile and task verification gates.">
</picture>

**How I work.** I check a ticket’s file references before trusting its diagnosis. I record the options we ruled out alongside the decision we kept. When I report a test count, I use the run output.

**On the drawing board.** I’ve also explored a coding-agent harness that keeps the beginning of a prompt stable as it compacts older context, so repeated turns can reuse the cache.

**Away from AI.** I use Formula 1 telemetry to compare laps and tyre strategies. [FastF1 Visuals](https://github.com/varadshajith/fastf1-visuals) · [Gram-yatra](https://github.com/varadshajith/Gram-yatra) · [GitSwipe](https://github.com/varadshajith/GitSwipe) · [Solnova](https://github.com/varadshajith/solnova)

</details>

<!-- public-activity:start -->

<details>
<summary>Public activity · Movie Recommendation · 2026-10-17</summary>

Latest default-branch commits and published releases. Checked every six hours. Dates are UTC.

- **MockMate Gemma** · [Commit 2026-08-03](https://github.com/varadshajith/mockmate-gemma/commit/d091caf3acf1e86e29d6f0503b4f2a4fd5aad4a4)
- **PromptPilot** · [Commit 2026-05-08](https://github.com/varadshajith/PromptPilot/commit/869b3ab32696f24c7740a7623753e6f6ab811a9e)
- **Recall Telegram Bot** · [Commit 2026-03-26](https://github.com/varadshajith/recall_telegram_bot/commit/cabbbfa43f1b2835d57244c3e9754b7dd1496a3d)
- **Movie Recommendation** · [Commit 2026-10-17](https://github.com/varadshajith/movie-recommendation/commit/4936a16037443cfeecb8adf97688423cd2e5c639)

</details>

<!-- public-activity:end -->

<a href="mailto:varadshajith@gmail.com">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/contact-dark.svg">
  <img src="assets/readme/contact-light.svg" width="100%" alt="Email Varad Shajith at varadshajith@gmail.com.">
</picture>
</a>

<p align="center"><a href="https://www.linkedin.com/in/varad-shajith-410347369">LinkedIn</a> · <a href="https://github.com/varadshajith">GitHub</a></p>
