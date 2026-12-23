"""Publish a snapshot-only commit, with one guarded non-fast-forward recovery."""
import subprocess

SNAPSHOT = "research-notes/publication-metrics.json"
PROTECTED = (
    SNAPSHOT,
    "research-notes/publications.json",
    "research-notes/sync_publication_metrics.py",
    "research-notes/zenodo_api.py",
    "research-notes/push_publication_snapshot.py",
    "research-notes/test_push_publication_snapshot.py",
    "research-notes/test_sync_publication_metrics.py",
    "research-notes/publication-metrics.js",
    "research-notes/test-publication-metrics.cjs",
    ".github/workflows/publication-metrics.yml",
)


def git(*args, check=True, capture=False):
    return subprocess.run(
        ["git", *args], check=check, text=True, capture_output=capture
    )


def output(*args):
    return git(*args, capture=True).stdout.strip()


def fail(message):
    print(message, flush=True)
    return 1


def main():
    if output("status", "--porcelain", "--untracked-files=no"):
        return fail("Refusing to push with tracked changes in the worktree.")
    commit = output("rev-parse", "HEAD")
    parents = output("rev-list", "--parents", "-n", "1", commit).split()
    if len(parents) != 2:
        return fail("Expected one snapshot commit with one parent.")
    base = parents[1]
    if output("diff", "--name-only", base, commit) != SNAPSHOT:
        return fail("Expected a snapshot-only commit.")
    if git("push", "origin", "HEAD:refs/heads/main", check=False).returncode == 0:
        return 0

    print("Push failed; inspecting the remote before any retry.", flush=True)
    deepen = ["--deepen=50"] if output("rev-parse", "--is-shallow-repository") == "true" else []
    git("fetch", "--no-tags", *deepen, "origin", "refs/heads/main")
    remote = output("rev-parse", "FETCH_HEAD")
    if remote == commit:
        print("Remote already contains the exact snapshot commit.", flush=True)
        return 0
    if remote == base:
        return fail("Remote has not advanced; not retrying an unrelated push failure.")
    if git("merge-base", "--is-ancestor", base, remote, check=False).returncode:
        return fail("Cannot prove remote is descended from the snapshot base.")
    if git("diff", "--quiet", base, remote, "--", *PROTECTED, check=False).returncode:
        return fail("Protected inputs, workflow or snapshot changed; refusing stale write.")

    # Only the reviewed snapshot commit is replayed; no force push or loop.
    git("checkout", "--detach", remote)
    if git("cherry-pick", commit, check=False).returncode:
        git("cherry-pick", "--abort", check=False)
        return fail("Snapshot replay failed; no retry push.")
    if output("diff", "--name-only", remote, "HEAD") != SNAPSHOT:
        return fail("Replay changed unexpected files; refusing push.")
    if git("push", "origin", "HEAD:refs/heads/main", check=False).returncode:
        return fail("One retry failed; leaving remote unchanged by this attempt.")
    print("Snapshot saved after one guarded retry.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
