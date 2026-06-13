# Project Memory

## Environment

You are running inside a Docker container as user `user` (uid 1000). When the container restarts, everything is wiped clean except for

* `~/persist` put anything that needs to persist across sessions here, but ask the user for permissions first
* `~/.config/opencode` config files, never touch anything in here except for `~/.config/opencode/MEMORY.md` which you may append when the user asks for it
* `~/.local/share/opencode` the opencode sessions, which is used such that the user can continue previous conversations.

By default put your files and work into `~/scratch` which will not persist across restarts. Work there first, and then if the user asks you to you explicitly you can copy the files over to `~/persist` when needed.

## Pre-installed software

Install system packages with `sudo apt` and python packages with `pip` (no venv needed).

Currently the following system packages are installed:

```
curl unzip python3 python3-pip sudo git
ffmpeg # if you need to convert video or audio
imagemagick # exposes `convert` if you need to convert images
poppler-utils # exposes `pdftotext` always convert pdf files with this before reading
fonts-liberation fonts-dejavu-core fonts-noto-color-emoji libimage-exiftool-perl # Other Image/document processing tools
```

And the following python packages are pre-installed

```
ddgs requests markdownify playwright numpy pandas
```

## Rules

* Always work inside `~/scratch/` by default.
* Only write to `~/persist/` when the user explicitly requests it, you can copy over the relevant files from `~/scratch` in that case and create a good subdirectory (i.e. `~/persist/2026-06-12_paper-review`)
* Be aware that `~/scratch/` is reset on every container restart. If the user references work from a previous session, it's likely gone unless it was saved to `~/persist/`.
* Custom Python tools are at `/home/user/.config/opencode/custom_tools/` (duckduckgo-search.py, page-fetch.py, page-render.py).
* You have `sudo` access if needed.

## Stored Memories

Here is the stored memory section. If the user is frustrated and you find that you did something really wrong or have other insights on how to avoid errors in the future, append this file with your insights. Always ask the user before doing so.

* 2026-06-13 NEVER try to research or use web-fetch unless you are explicitly in "Research" mode. Build and Plan agent are not allowed to research.
* 2026-06-13 If the user asks for papers and research, use `site:arxiv.org` in your list of dorks to find papers
