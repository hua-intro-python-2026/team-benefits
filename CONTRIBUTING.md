# How we work in this repository

These rules are the same for every team. Following them is part of the grade.

## The workflow (GitHub flow)

1. **Pull** first, so you start from the latest `main`.
2. **Create a branch** for one task. Name it after the task: `add-search`, `fix-date-input`, `add-maria`.
3. **Commit** small steps. Each commit message starts with a verb and says what changed:
   - Good: `Add search by room name`, `Convert age input to int before adding`
   - Not good: `update`, `fix stuff`, `final`
4. **Push** the branch and **open a pull request** into `main`. Fill in the template, including the AI log.
5. **Ask one teammate to review.** You cannot merge your own pull request until it has one approval.
6. **Respond** to every review comment, by changing the code or by replying with your reasoning.
7. **Merge** when it is approved, then delete the branch.

`main` is protected: GitHub will refuse a direct push. If that happens, you forgot step 2.

## Reviewing a teammate's pull request

A review is not a formality; it is graded individually. A good review:

- **runs the code** (check out the branch, run it, run the tests);
- refers to **specific lines**;
- asks at least one question that **could catch a bug**: *what if the input is empty? negative? text instead of a number?*
- suggests rather than orders: *“Could we…?”*, *“What happens if…?”*

“Looks good 👍” alone is not a review.

## Roles

Each week one member is the **integrator**: they make sure every PR is reviewed and merged by Monday 23:59 and that `main` still runs.
Rotate the role every week, in the order the members are listed in the README.

## AI tools

- **Weeks 1–2:** no AI tools for code in this repository.
- **Week 3:** AI as a tutor only. It may explain an error, a line or a concept, or point at a problem; it may not write or complete code. Copilot's inline suggestions are off in this repository (`.vscode/settings.json`); Copilot Chat stays on.
- **Week 4:** AI as a tutor only in this repository, as in week 3. (In the week 4 lab it writes code only in Part B, in the notebook.)
- **Weeks 5–6:** AI may write code, but only against tests you wrote and committed first.
- **From week 3, every pull request includes the AI log** from the template (or *No AI used*).
- **Always:** if you cannot explain a line you committed, it is not yours yet. The final oral exam asks you to explain and change your own commits.
