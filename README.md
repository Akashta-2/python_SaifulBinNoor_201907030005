# Python tutorials — Saiful Bin Noor

One Git repository containing five separate tutorial folders. Each program is independent; run it from the repository root using the commands below.

| Folder | Task | Run / documentation |
| --- | --- | --- |
| Tutorial_1 | Movie admission logic | `python3 Tutorial_1/admission.py`; `w2_tutorial.md` and flowchart |
| Tutorial_2 | Quiz average and pass/fail | `python3 Tutorial_2/Student_Ave_Calc.py`; `w3_documentation.ipynb` |
| Tutorial_3 | Café bill | `python3 Tutorial_3/main.py`; `w5_documentation.md` |
| Tutorial_4 | Food order debugging and pytest | `python3 Tutorial_4/main.py`; `W7_documentation.txt` |
| Tutorial_5 | Modular delivery receipt | `python3 Tutorial_5/main.py`; local `README.md` and demonstration |

## Setup and tests on macOS
The programs require Python 3. Set up an isolated environment for pytest:
```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-dev.txt
python3 -m pytest Tutorial_4 -v
```
Open the Tutorial 2 notebook in VS Code with notebook support or Jupyter to read its documentation. It contains Markdown analysis, not a second application.

## Source instructions and naming
The folder names follow the five links supplied. The drawings use different week numbers; this mapping preserves the requested filenames without creating duplicate folders.

| Folder | Drawing label / requested folder | Source |
| --- | --- | --- |
| Tutorial_1 | Tutorial 1 / tutorial_1 | [Instructions](https://docs.google.com/drawings/d/145-972uZjhFu0kkwuuYIgwR_7KVb0B7COB9khDFfZG4/edit) |
| Tutorial_2 | week_3 | [Instructions](https://docs.google.com/drawings/d/1kXS9NuC4G5waQYuz87ZzQ0bSpnd8eojTZgg1DObu54o/edit) |
| Tutorial_3 | Tutorial_3 / week 5 documentation | [Instructions](https://docs.google.com/drawings/d/1RrvA4AGe0puYB4FLxQiCqD37pGicwRtN_Z0JhAiGk9c/edit) |
| Tutorial_4 | Week 7 / Tutorial 7 / week_7 | [Instructions](https://docs.google.com/drawings/d/1dejbn1FC_uA6ktlHuwiUmzIsx-x7abZZLO089fhxgeg/edit) |
| Tutorial_5 | Week 8 / Tutorial 8 / week_8 | [Instructions](https://docs.google.com/drawings/d/1rp1PwXsiL3Ykb7DYPLFoE6EdAzgPIO_a0ilk8vADkt0/edit) |

Existing Tutorial 3 code and documentation are retained. Tutorial 1's earlier Hello World exercise is also retained; the admission scenario is added alongside it.
