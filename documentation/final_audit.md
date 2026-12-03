# Final Assessment Audit
Status key: **Verified** = created and checked by running it here · **Drafted** = written, but you must read/verify/own it · **YOU** = an action only you can do. Nothing is marked complete unless it was actually done.

| Official requirement | Where it is addressed | Evidence | Status |
|---|---|---|---|
| Implement an application modelling data storage in structures, processed with algorithms | `main.py`, `library.py`, `algorithms.py` | App run end-to-end (two sessions, persistence confirmed); 59/59 tests pass | Verified |
| Report ~1,000 words comparing algorithm performance with Big O (LO1) | `report/COM5013_CW1_Report.md` §2-3 | Table of best/avg/worst costs; benchmark in `benchmark_results.md` | Drafted (951 words excl. table/refs; 1,130 if table counted) |
| Report justifies selection of algorithms and structures (LO2) | Report §4-5 | Each choice tied to requirements; honest trade-off (exact-title re-sort) | Drafted |
| Introduce scenario, key features, requirements | Report §1; `system_design.md` | FR1-FR18 listed | Drafted |
| Discuss alternatives (e.g. collisions: chaining vs open addressing; Merge vs Bubble sort) | Report §2 | Chaining/open addressing named; built-in dict used (limitation stated) | Drafted |
| Best, worst and average case | Report §3 table | Table with all three columns | Drafted - check against your lecture notes |
| Harvard referencing; authoritative sources (KeyLinks) | Report reference list | 3 sources verified by web search (CLRS 4th ed.; Sedgewick & Wayne 4th ed.; Python docs time-complexity page) | Drafted - **YOU:** check KeyLinks list, confirm claims against your copies, set Accessed date |
| Implement chosen structures/algorithms in code (LO3) | `algorithms.py`, `library.py` | Hand-written linear search, binary search, merge sort; mutation check showed tests catch breakage | Verified |
| Commit history tracked on GitHub (marks lost if absent) | `github_guide.md` | No repo or commits exist yet | **YOU** |
| GitHub wiki documenting development | `documentation/wiki/*.md` | 8 pages ready to paste | Drafted - **YOU** publish |
| GitHub issues used to plan/manage work | `github_guide.md` §7 | 16 issue titles | **YOU** create and close them |
| snake_case, code quality, standards | All `.py` files | Docstrings, snake_case, small functions, encapsulated Book/User | Verified (manual review only; no linter run) |
| Tests: empty structure | L11, A02, A06, A10, S02, S03 | Passed | Verified |
| Tests: only zero/null values | A03, A12, L12, L13, S07 | Passed | Verified |
| Tests: 1,000,000 values | A17 (1,000,000 ints sort + search) | Passed (library-level test uses 100,000 books: L26) | Verified |
| Tests: integers > 64 bits | L15, A09, A15, A18, S01, M02 | Passed | Verified |
| Document tests (ID, description, input, expected, actual, pass/fail) | `documentation/testing_report.md` | Generated from real run, 59/59 PASS | Verified |
| Source code in Turnitin submission | `report/source_code_appendix.txt` | 1,509 lines | **YOU** paste/attach |
| GitHub repository URL in submission | - | - | **YOU** |
| In-class demonstration and explanation | `demonstration_guide.md` | Script, class/function walkthrough, 20 Q&A | Drafted - **YOU** rehearse |
| AI use: do not over-rely; be able to discuss | `demonstration_guide.md` §7 Q20 | - | **YOU** read, run and understand each file; be honest about AI use |
| Submission: Thu 10 Dec 2026, 2pm | `development_plan.md` | - | **YOU** |
| Master instruction: 18 app features | `main.py` menu (options 1-14 + validation, errors, save) | Each exercised by tests/session | Verified |
| Master instruction: folder structure | Project root | See README; extra files added: `exceptions.py`, `tests/test_storage.py`, `tests/test_main.py`, `run_tests_report.py`, `benchmark.py`, `github_guide.md`, `final_audit.md` | Verified |
| Master instruction: custom hash map | - | Not implemented: built-in `dict` used and disclosed | Known limitation |
| Marking bands 72%+ | - | I cannot guarantee a grade. Strongest levers left: genuine commit history, your own wording, rehearsed demo | - |
