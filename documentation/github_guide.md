# GitHub Guide (actions YOU must perform - nothing here has been done for you)

**Important:** the brief says marks are lost without a commit history, and the demo checks that the work is yours. I have not created any repository, commits or dates. Commit as you genuinely work: after each small step, run the tests, then commit. Do not backdate commits or squash everything into one. Because the code already exists, make your history honest and real: re-read each file, make your own small improvements (better comments, a new test, a fix you find), and commit them as you do them.

## 1. One-time setup
```bash
git --version                                   # install Git if missing
git config --global user.name  "Your Name"
git config --global user.email "your-github-email@example.com"
```
Create an empty repo on github.com: New repository -> name `library-management-system` -> Public (or private shared with your tutor) -> **do not** add README/.gitignore -> Create. Then Settings -> Features -> tick **Wiki** and **Issues**.

## 2. Create issues first (planning evidence)
Create issues #1-#16 (list below) on GitHub -> Issues -> New issue. Close each one **from a commit message** (`Closes #4`) or the web UI when finished, so Issues show real planning and progress.

## 3. Suggested commit sequence
Run inside the project folder. Each block = one commit. Replace nothing in the commands except the URL at the end. (Do the early `git init` step now, and spread the later commits over the days you really work.)
```bash
git init -b main
git add .gitignore README.md requirements.txt
git commit -m "Set up project structure and README skeleton (#1)"

git add exceptions.py models.py
git commit -m "Add Book and User models with validation and custom exceptions (#2, #3)"

git add algorithms.py tests/__init__.py tests/base.py tests/test_algorithms.py
git commit -m "Implement linear search, binary search, merge sort and bubble sort with tests (#4, #5)"

git add library.py tests/test_library.py
git commit -m "Add Library class: books, users, borrow/return rules with tests (#6, #7, #8)"

git add storage.py tests/test_storage.py
git commit -m "Add JSON storage with bad-record handling and tests (#9)"

git add main.py tests/test_main.py
git commit -m "Add menu-driven interface with input validation (#10)"

git add run_tests_report.py benchmark.py documentation/testing_report.md documentation/benchmark_results.md data/
git commit -m "Add test report generator, benchmark and sample data (#11, #12)"

git add documentation/ report/
git commit -m "Add design, plan, demo guide, GitHub guide and report draft (#13, #14)"
```
Good practice: after the above, keep committing real changes (e.g. `git commit -m "Fix: <what you fixed>"`). If you hit a bug and fix it, commit the fix - that is exactly the "debugging activity" the brief wants.

## 4. Publish
```bash
git remote add origin https://github.com/<your-username>/library-management-system.git
git push -u origin main
```
(GitHub will ask you to sign in; use a personal access token or GitHub CLI `gh auth login` if prompted.) Check on github.com that **Commits** shows your history.

## 5. Wiki
GitHub repo -> Wiki -> Create the first page, then paste each file from `documentation/wiki/` as its own page (`Home`, `Requirements`, `System-Design`, `Data-Structures`, `Algorithms`, `Implementation`, `Testing`, `Known-Limitations`). Edit them into your own words. Or clone the wiki: `git clone https://github.com/<user>/library-management-system.wiki.git`, copy the files in, `git add . && git commit -m "Add wiki" && git push`.

## 6. Submission checklist
* Report (~1,000 words) + **source code** (use `report/source_code_appendix.txt`) + **GitHub URL** in the Turnitin file; check the handbook on whether the appendix counts toward the word limit.
* Repo keeps commit history, Issues and Wiki (do not delete or force-push over history).
* Re-run `python run_tests_report.py` before submitting; all tests must pass.
* Update the Accessed date in the reference list to the day you check the Python docs page.

## 7. GitHub Issues list
1. Set up repository and project structure
2. Create Book and User models with validation
3. Create custom exception classes
4. Implement linear search and binary search
5. Implement merge sort (and bubble sort for comparison)
6. Implement Library add/get/update/delete books
7. Implement user registration
8. Implement borrow and return rules
9. Implement JSON save/load with invalid-record handling
10. Build menu-driven interface with input validation
11. Write unit tests (normal, boundary, failure cases)
12. Add large-data tests (1,000,000 values; > 64-bit integers) and benchmark
13. Write design documentation and wiki
14. Write 1,000-word report with Harvard references
15. Prepare and rehearse in-class demonstration
16. Submit to Turnitin with GitHub URL
