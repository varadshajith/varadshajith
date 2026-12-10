<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/cover-dark.svg">
  <img src="assets/readme/cover-light.svg" width="100%" alt="Varad Shajith · AI / research engineering · Nashik, CS ’28. I build systems that show their work.">
</picture>

I’m **Varad Shajith**, a CS student in Nashik. The bugs I care about are the ones that look like success. An interview coach once gave the same recording three different scores. Replaying that recording told me more than any single score could.

[Email](mailto:varadshajith@gmail.com) · [LinkedIn](https://www.linkedin.com/in/varad-shajith-410347369) · [Selected work](#selected-work)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/focus-dark.svg">
  <img src="assets/readme/focus-light.svg" width="100%" alt="Right now. Clinic security, local AI systems, MockMate Gemma and PromptPilot.">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/stack-marquee-dark.svg">
  <img src="assets/readme/stack-marquee-light.svg" width="100%" alt="Stack including llama.cpp, Gemma, Whisper, Piper, FastAPI, PostgreSQL, SQLite, Redis, Flutter, React, Chrome MV3, Podman and Fedora.">
</picture>

## Selected work

<!-- To feature new work, add a heading, describe your contribution and the evidence, then link the public source. The activity section below is maintained separately. -->

### Clinic system

I own security on a three-person team running software for a medical practice. The backup server can encrypt patient data, but only an offline key-holder can restore it. The encrypted file binds the list of recipients to its authentication tag. Removing a recipient makes verification fail.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/backup-dark.svg">
  <img src="assets/readme/backup-light.svg" width="100%" alt="The backup wraps the data key for two offline key-holders. Either can restore it independently.">
</picture>

<details>
<summary>Explore the backup design and security case study</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/clinic-dark.svg">
  <img src="assets/readme/clinic-light.svg" width="100%" alt="clinic system, running, private: backups the server cannot read. Three-person team, live for a real practice; I own the security lane. Backups wrap a data key under X25519, HKDF-SHA256 and AES-256-GCM for two offline key-holders, with the header bound as associated data, so stripping a recipient breaks the tag. No decrypt function exists anywhere in app/; restore happens offline, by hand. 30k lines in app/, 2,073 tests, 36 migrations, CI against Postgres 17.">
</picture>

</details>

### Local AI systems · foreman

I’m building a harness that gives coding agents isolated copies of the same task. The first patch that applies, compiles and passes the task’s verification command wins. The harness passes 19 tests with mock workers and the network off. The live tournament benchmark is still unmeasured.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/workers-dark.svg">
  <img src="assets/readme/workers-light.svg" width="100%" alt="Workers run in separate worktrees. The first patch to pass the task’s verification command wins.">
</picture>

<details>
<summary>Follow a mock tournament through the verification gates</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/foreman-dark.svg">
  <img src="assets/readme/foreman-light.svg" width="100%" alt="foreman, building: verification that isn&#x27;t an opinion. Each task fans out to K CLI workers in isolated git worktrees; the first diff that applies, compiles and passes the task&#x27;s own verify_cmd wins. No model grades another model&#x27;s work. Beta posteriors per (task type, worker) learn the routing. 19 tests, mock adapters, no network. Animated diagram: five workers race through applies, compiles and passes-verify_cmd gates; failures are crossed out, the first to pass merges, late passers are discarded.">
</picture>

</details>

### [MockMate Gemma](https://github.com/varadshajith/mockmate-gemma)

I led architecture and model integration for a four-person team building an offline interview coach. On one recorded answer, the grader returned **65, 75 and 75**. Setting its temperature to zero made the score repeatable. On an RTX 4050 Mobile, transcribing a 30-second clip took **2.3 seconds**.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/inference-dark.svg">
  <img src="assets/readme/inference-light.svg" width="100%" alt="Gemma transcribes the recording and grades the answer locally.">
</picture>

<details>
<summary>Inspect the audio pipeline, replay log and measurements</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/mockmate-dark.svg">
  <img src="assets/readme/mockmate-light.svg" width="100%" alt="03 mockmate-gemma, offline: bugs that produced confident, wrong output. Offline interview coach, local Gemma 4 E4B on a 6 GB card, network off; the model that grades is the model that listened. Pipeline: pw-record, Smart Turn v3, Gemma 4 E4B via llama-server, Piper TTS; bge-small memory. Replayed log: a grader at temperature above 0 scored 65, 75, 75 on identical input; at 0.0 there is 0-point variance. A regression test rebuilt its own copy of the prompt. An embedding server without --pooling mean compared [CLS] tokens. Audio past 30 s was silently dropped. Measured on an RTX 4050 Mobile: 2.3 s per 30 s clip, 5/5 rubric slot detection, 27 ms memory retrieval at 50 entries, ~4,201 of 6,141 MB VRAM.">
</picture>

</details>

### [PromptPilot](https://github.com/varadshajith/PromptPilot)

A Chrome extension that lets you review a rewrite before sending your prompt. If a suggestion changes your intent or fails validation, the extension keeps your original wording. You can accept, edit or dismiss the suggestion, and you choose when to send.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/rewrite-dark.svg">
  <img src="assets/readme/rewrite-light.svg" width="100%" alt="The validator routes a rewrite to review or keeps the original prompt. Sending stays with the user.">
</picture>

## More work

- **[Recall Telegram Bot](https://github.com/varadshajith/recall_telegram_bot)** turns voice notes into a brief with decisions, next steps and blockers.
- **[Movie Recommendation · Reel](https://github.com/varadshajith/movie-recommendation)** uses swipe choices to recommend movies and TV shows. Built as a Web Technologies course project.

<details>
<summary>More projects and engineering notes</summary>

[Gram-yatra](https://github.com/varadshajith/Gram-yatra) · [FastF1 Visuals](https://github.com/varadshajith/fastf1-visuals) · [GitSwipe](https://github.com/varadshajith/GitSwipe) · [Solnova](https://github.com/varadshajith/solnova)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/how-dark.svg">
  <img src="assets/readme/how-light.svg" width="100%" alt="Engineering notes on checking source references, recording rejected decisions and reporting measured results.">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/stack-dark.svg">
  <img src="assets/readme/stack-light.svg" width="100%" alt="Daily tools, backend and app technologies, model runtimes and motorsport interests.">
</picture>

</details>

## Public project activity

Latest commit on each featured public repository’s default branch. Checked weekly.

<!-- public-activity:start -->

- [Movie Recommendation · 2026-10-17](https://github.com/varadshajith/movie-recommendation/commit/4936a16037443cfeecb8adf97688423cd2e5c639)
- [MockMate Gemma · 2026-08-03](https://github.com/varadshajith/mockmate-gemma/commit/d091caf3acf1e86e29d6f0503b4f2a4fd5aad4a4)
- [PromptPilot · 2026-05-08](https://github.com/varadshajith/PromptPilot/commit/869b3ab32696f24c7740a7623753e6f6ab811a9e)
- [Recall Telegram Bot · 2026-03-26](https://github.com/varadshajith/recall_telegram_bot/commit/cabbbfa43f1b2835d57244c3e9754b7dd1496a3d)

<!-- public-activity:end -->

[Contact me by email](mailto:varadshajith@gmail.com) · [LinkedIn](https://www.linkedin.com/in/varad-shajith-410347369)
