#!/usr/bin/env python3
"""shared config for the living wiki build pipeline.

resolution order (wake-trigger pattern): env var > config file > default.
config file: ~/.config/living-wiki-explorer/config.json — a json object
whose keys are the LIVING_WIKI_* names below. env vars win over the file.

a fork sets the vars (or the file) to point at its own drive cli, drive
folder, and dirs; with nothing set the build runs against oz's wiki, as
it does today. the drive ids below are public identifiers, not secrets —
they were already in the repo before this module existed.
"""
import json, os

CONFIG_FILE = os.path.expanduser("~/.config/living-wiki-explorer/config.json")

DEFAULTS = {
    # google workspace cli used for drive + docs calls
    "LIVING_WIKI_DRIVE_CLI": "/opt/hatch/bin/hatch_gws_cli",
    # drive folder id of the wiki root ("RAG / The Living Wiki")
    "LIVING_WIKI_DRIVE_ROOT_ID": "1Nou2p82H6VBOWMt-JWPDmm4hCkfiv4Rq",
    # working dir where crawl.py writes tree/downloads/doc-bodies
    "LIVING_WIKI_BUILD_DIR": "~/workspace/vercel-apps/living-wiki-explorer-build",
    # repo/app dir: plates.py writes plates/ here, build_data.py writes data.json
    "LIVING_WIKI_APP_DIR": "~/workspace/vercel-apps/living-wiki-explorer",
    # drive file ids redacted from every body before it ships (comma-separated,
    # or a json list in the config file): the forensics folder/report ids
    "LIVING_WIKI_EXCLUDED_FILE_IDS": "13NlWQtWnq_HsKl5ede7t8biku-4R-Wai,1mVWSzrNnCwKQILQuYZSvvEswfev_FWA0",
}

_file_config = {}
try:
    with open(CONFIG_FILE, encoding="utf-8") as fh:
        _file_config = json.load(fh)
except (OSError, ValueError):
    _file_config = {}


def get(name):
    if name in os.environ:
        return os.environ[name]
    if name in _file_config:
        return _file_config[name]
    return DEFAULTS[name]


def get_path(name):
    return os.path.expanduser(get(name))


def get_list(name):
    raw = get(name)
    if isinstance(raw, list):
        return [str(x).strip() for x in raw if str(x).strip()]
    return [x.strip() for x in str(raw).split(",") if x.strip()]


DRIVE_CLI = get("LIVING_WIKI_DRIVE_CLI")
DRIVE_ROOT_ID = get("LIVING_WIKI_DRIVE_ROOT_ID")
BUILD_DIR = get_path("LIVING_WIKI_BUILD_DIR")
APP_DIR = get_path("LIVING_WIKI_APP_DIR")
EXCLUDED_FILE_IDS = get_list("LIVING_WIKI_EXCLUDED_FILE_IDS")
