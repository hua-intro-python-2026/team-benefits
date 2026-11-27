# GitHub cheat sheet

Keep this open while you work. The slides "Part 0 · Getting started with GitHub" explain each step with diagrams.

## The picture

```
your folder ──add──▶ staging ──commit──▶ local history ──push──▶ GitHub
     ▲                                                              │
     └──────────────────────────── pull ◀───────────────────────────┘
```

- **Commit**: a saved snapshot of all files, with a message, an author and an id. Only on your laptop until you push.
- **Branch**: a separate line of commits for one task. `main` always works; nobody pushes to it directly.
- **Pull request (PR)**: "please check my branch before it goes into main". A teammate reviews, then it is merged.

## Every task in this team repository

1. Switch to `main` and **Sync Changes** (pull) to get the latest.
2. **Create a new branch** for the task (click the branch name, bottom left): e.g. `add-late-fee`.
3. Edit, **stage** (+), **commit** with a clear message. Repeat in small steps.
4. **Publish Branch**, then on GitHub click **Compare & pull request**.
5. Fill in the PR template, including the **AI log** (from week 3), and choose your teammate as **reviewer**.
6. Your teammate reviews: runs the code, comments on lines, then **Approve** or **Request changes**.
7. Push fixes to the same branch if needed. When approved: **Merge pull request**, then **Delete branch**.
8. Back to step 1 for the next task.

## Button or command

| I want to… | In VS Code | In the terminal |
|---|---|---|
| Copy a repository (once) | Source Control › Clone Repository | `git clone <link>` |
| Get the latest | Sync Changes | `git pull` |
| Start a task | Branch name › Create new branch… | `git switch -c add-late-fee` |
| Change branch | Branch name › pick one | `git switch main` |
| See what changed | Source Control list | `git status` |
| Choose changes for the next commit | + next to the file | `git add app/costs.py` |
| Save a snapshot | Message › Commit | `git commit -m "Add late fee"` |
| Send to GitHub | Publish Branch, then Sync Changes | `git push` |

## Good habits (graded)

| What | Do | Example |
|---|---|---|
| Branch name | One task, short, hyphens | `add-late-fee`, `fix-empty-list` |
| Commit message | Start with a verb, say what changed | `Add search by room name` |
| Pull request | What, why, how to test, AI log | The template asks for each |
| Review | Run it, comment on a line, ask a question | "Line 12: what if the list is empty?" |

## When things go wrong

| You see | It means | Do this |
|---|---|---|
| "Author identity unknown … Please tell me who you are" | Git doesn't know your name yet | `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"` |
| Push rejected: "Repository rule violations … through a pull request" | You committed on `main` | Create a branch from where you are, publish it, open a PR. Ask before deleting anything. |
| "Updates were rejected because the remote contains work that you do not have locally" | Your teammate pushed first | Sync Changes (pull), then push again |
| Repository not found, or the invitation link expired | Not accepted, wrong account, or older than 7 days | Sign in with your course username; ask for a new invitation |
| PR says "This branch is out-of-date with the base branch" | `main` moved after you branched | Click **Update branch** on the PR page |
| "No module named pytest" | pytest is not installed | `python -m pip install pytest` |
| A merge conflict | You and your teammate changed the same lines | Ask for help; we practise this in week 4 |

## Two repositories, two ways of working

| | `ex-<your-username>` | `team-<team-name>` |
|---|---|---|
| For | Weekly exercise sets | Your team project |
| Who sees it | You and the instructor | Everyone (public) |
| Branches and PRs | Not needed: commit to `main` and push | Always: `main` is protected |
| Graded | Automatically, at your last push before Monday 23:59 | By the instructor: PRs, reviews, AI logs |
