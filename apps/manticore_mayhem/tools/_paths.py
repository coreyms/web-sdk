"""Where the Manticore build scripts read their source art (and write their working files).

Every tools/*.py that once read ~/Desktop/Manticore Mayhem takes its roots from here, so a rebuild needs only the
project directory (Corey, 2026-11-30: "I only want build dependancies moved to the project folder, like we did for
Runover Reindeer so the game can be built without the desktop folder"). tools/ART_SRC.md lists, per script, what it
reads and whether it still runs.

  ART_SRC       the app's art-src/ folder (git-ignored). It keeps the layout of Corey's Desktop working folder
                "Manticore Mayhem", so images/ui/model/layered/body.png means the same file in both. Only the files a
                script reads were moved in. Set MM_ART_SRC to read another copy instead (for example a backup drive).
  DESK_ARCHIVE  ART_SRC/_desktop_archive: what a script read from ~/Desktop/_archive (outside the working folder),
                under the same folder names.
  PREVIEW_OUT   the app's git-ignored preview-out/: check images and working files no later script reads.

Resolved from this file's own location, never from the working directory or HOME.
"""

import os
import sys

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART_SRC = os.path.abspath(os.environ.get("MM_ART_SRC") or os.path.join(APP, "art-src"))
DESK_ARCHIVE = os.path.join(ART_SRC, "_desktop_archive")
PREVIEW_OUT = os.path.join(APP, "preview-out")


def need(tool, *paths):
    """stop with one line naming the first input that is not there (several inputs were lost before the move into
    art-src/; tools/ART_SRC.md says which)"""
    for p in paths:
        if not os.path.exists(p):
            sys.exit(f"{tool}: missing input {os.path.relpath(p, APP) if p.startswith(APP) else p} (see tools/ART_SRC.md)")
