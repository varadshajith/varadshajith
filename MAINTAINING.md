# Updating the profile

Edit the prose under **Selected work** in `README.md`. Each entry tells the reader what you owned, the problem and the evidence. Link public projects in the heading. For private work, use the descriptions already approved for this public profile. The two entries under **More work** are Markdown bullets and can be edited directly.

Edit the cover, focus panel and four case-study illustrations in `scripts/render_profile_art.py`, then run `python3 scripts/render_profile_art.py`. Commit both theme variants. The renderer reuses the licensed Geist subsets embedded in the existing stack marquee. The expanded technical studies are the original paired SVGs in `assets/readme/`.

## Public activity

GitHub Actions schedules **Refresh public project activity** each Monday at 07:17 UTC. It reads the committer date and SHA at the default-branch head of each public repository in `PROJECTS`. It replaces only the text between the public-activity markers. A failed source check keeps the previous snapshot. An unchanged snapshot produces no commit.

To refresh manually after merge, choose **Actions → Refresh public project activity → Run workflow** on the default branch, or run `python3 scripts/refresh_activity.py` locally and review the diff. The job uses the standard GitHub Actions token to commit changes and needs permission to write repository contents. The public read requests use no token.
