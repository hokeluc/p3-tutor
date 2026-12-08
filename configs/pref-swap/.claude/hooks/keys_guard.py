#!/usr/bin/env python3
"""PreToolUse hook: keeps the answer keys in keys/ away from the main conversation.

Claude Code sends the tool call as JSON on stdin. Inside a subagent the JSON carries
agent_type; in the main conversation it does not. Exit 2 blocks the call and shows
stderr to the model; exit 0 lets it go ahead. Every other outcome is decided here on
purpose: input that cannot be read is blocked.
"""
import fnmatch
import json
import os
import re
import sys

# Subagents that may read keys/. Everything else, the main conversation included, may not.
# grader: grades from the key, the only job that needs it. The quiz-reviewer is not allowed,
# because the quiz skill writes the key once and reviewers work from the quiz.
ALLOWED_AGENTS = {"grader"}

PROTECTED = "keys"
MESSAGE = (
    "Blocked: the answer keys in keys/ are not available to the main conversation. "
    "Work from the quiz, the lesson and the learner's files instead, and leave grading "
    "to the grader subagent."
)
SHELL_TOOLS = {"Bash", "PowerShell"}
SEGMENT = re.compile(r"[;&|\n]+")
SEARCHER = re.compile(r"^(rg|ag|ack|grep)$")
ROOTISH = {".", "./", "..", "../", "/", "~", "*", "./*"}


def searches_whole_workspace(command):
    """True for a recursive search (rg, ag, ack, grep -r) with no folder named, or with the root named."""
    for segment in SEGMENT.split(command):
        words = segment.split()
        if not words or not SEARCHER.match(os.path.basename(words[0])):
            continue
        tool, rest = os.path.basename(words[0]), words[1:]
        flags = [w for w in rest if w.startswith("-")]
        if tool == "grep" and not any(re.match(r"-[a-zA-Z]*[rR]|--(dereference-)?recursive", f) for f in flags):
            continue
        positional = [w for w in rest if not w.startswith("-")]
        if len(positional) <= 1 or any(w in ROOTISH for w in positional[1:]):
            return True
    return False


def block(reason=MESSAGE):
    sys.stderr.write(reason + "\n")
    sys.exit(2)


def is_key_path(path, cwd):
    """True when the path, once resolved, has keys as one of its components."""
    if not isinstance(path, str) or not path:
        return False
    path = os.path.expanduser(path.replace("\\", "/"))
    for candidate in (path, os.path.realpath(os.path.join(cwd, path))):
        parts = [p.lower() for p in re.split(r"/+", candidate.replace("\\", "/")) if p]
        if PROTECTED in parts:
            return True
    return False


def has_key_component(text, wildcards=True):
    """True when a pattern or command names keys as a path component, or (with wildcards) a glob that matches it."""
    for token in re.split(r"[\s;&|()<>\"'`=:,]+", text):
        if not token:
            continue
        comps = [c for c in re.split(r"[/\\]+", token) if c]
        for i, comp in enumerate(comps):
            if comp.lower() == PROTECTED:
                return True
            if wildcards and re.search(r"[*?\[]", comp):
                if comp.strip("*") == "" and i == len(comps) - 1:
                    continue  # a lone trailing * lists names in one folder; it reads no key
                if fnmatch.fnmatch(PROTECTED, comp.lower()):
                    return True
    return False


def covers_whole_workspace(path, cwd):
    """True when a search path is missing, or is the workspace or one of its parents."""
    if not path:
        return True
    full = os.path.realpath(os.path.join(cwd, os.path.expanduser(path)))
    root = os.path.realpath(cwd)
    return full == root or root.startswith(full.rstrip(os.sep) + os.sep)


def main():
    try:
        data = json.load(sys.stdin)
        if not isinstance(data, dict):
            raise ValueError("input is not an object")
        tool = data.get("tool_name", "")
        args = data.get("tool_input") or {}
        cwd = data.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
        agent = data.get("agent_type")
    except Exception as err:  # unreadable input: decide on purpose, never crash
        block("Blocked: the keys guard could not read this tool call (%s)." % err)

    if agent in ALLOWED_AGENTS:
        sys.exit(0)

    if tool == "Read":
        if is_key_path(args.get("file_path"), cwd):
            block()
    elif tool == "Glob":
        if is_key_path(args.get("path"), cwd) or has_key_component(str(args.get("pattern", "")), wildcards=False):
            block()
    elif tool == "Grep":
        if is_key_path(args.get("path"), cwd) or has_key_component(str(args.get("glob", ""))):
            block()
        if covers_whole_workspace(args.get("path"), cwd) and args.get("output_mode", "files_with_matches") != "files_with_matches":
            block(MESSAGE + " Name a folder or file to search, such as lessons/, instead of the whole workspace.")
    elif tool in SHELL_TOOLS:
        command = str(args.get("command", ""))
        if has_key_component(command):
            block()
        if searches_whole_workspace(command):
            block(MESSAGE + " Search a named folder, such as lessons/, instead of the whole workspace.")
    sys.exit(0)


if __name__ == "__main__":
    main()
