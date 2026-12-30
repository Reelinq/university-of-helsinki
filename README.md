# University of Helsinki

Courses I have taken from the University of Helsinki.

| Folder | Course |
|---|---|
| [`full-stack-open`](https://github.com/Reelinq/fullstackopen-course) | [Full Stack Open](https://fullstackopen.com/en/) |
| [`python-programming-mooc-2024`](python-programming-mooc-2024) | [Python Programming MOOC 2024](https://programming-24.mooc.fi/) |
| [`cyber-security-base-2025`](cyber-security-base-2025) | [Cyber Security Base](https://cybersecuritybase.mooc.fi/), 2025–2026 edition: Securing software (completed) and Introduction to cyber security (essays only, not finished) |

## Why is Full Stack Open a submodule?

Part 11 of the course covers CI/CD, and its GitHub Actions workflows only run from the root of a repository. Moving the course here would break those pipelines and disconnect their deployment secrets, so it stays in [its own repository](https://github.com/Reelinq/fullstackopen-course) and is linked here as a submodule.

To download everything, clone with:

```bash
git clone --recurse-submodules https://github.com/Reelinq/university-of-helsinki.git
```
