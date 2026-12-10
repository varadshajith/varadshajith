# Updating the profile

The four **Selected work** disclosures in `README.md` are in portfolio order. Edit their summaries and first-person paragraphs directly. The two side projects and the profile source follow them. Keep approved private-project descriptions in the README and link public evidence where available.

The cover, technical studies, marquee and contact wave are paired SVGs in `assets/readme/`. Their outer surfaces are transparent so GitHub supplies the page background. Edit the four “Right now” illustrations in `scripts/render_profile_art.py` and run `python3 scripts/render_profile_art.py` to generate the light and dark assets. They reuse the marquee’s licensed Geist subsets. Each illustration also has a still state for reduced motion.

## Automatic updates

After merge, **Refresh public project activity** runs at 00:17, 06:17, 12:17 and 18:17 UTC. Changing the workflow or its source list on `main` also triggers it. GitHub can delay scheduled runs. The job reads the current default-branch commit and GitHub’s latest published release from each public repository in `PROJECTS`. The folded activity summary names the most recent change. Inside, the projects retain their editorial order.

Only the content between the activity markers is generated. All sources must succeed before the README is replaced. A failed fetch leaves the last snapshot in place, and an identical snapshot produces no commit. The job uses the repository’s built-in token. It needs permission to write repository contents for the update.

For an immediate refresh, select **Actions → Refresh public project activity → Run workflow** on the default branch. To preview locally, run `python3 scripts/refresh_activity.py` and inspect the diff. GitHub can disable schedules after 60 days of repository inactivity. The same Actions screen lets a maintainer re-enable the workflow.
