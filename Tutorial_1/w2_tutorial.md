# Tutorial 1 — Movie admission policy

## Inputs, process and output
Inputs: age in whole years, whether accompanied by an adult, and whether the ticket is valid.
Process: check age >= 13, combine it with adult accompaniment using OR, then require a valid ticket using AND.
Output: admission allowed or admission denied.

The ticket requirement applies to everyone: `(age >= 13 OR accompanied_by_adult) AND valid_ticket`.

## Truth table
A = age >= 13; B = accompanied by an adult; C = valid ticket. 1 means true; 0 means false.

| A | B | C | A OR B | (A OR B) AND C |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 1 |

## Algorithm
1. Read and validate age and the two yes/no answers.
2. Determine whether the visitor is at least 13 OR accompanied by an adult.
3. Require a valid ticket as well.
4. Display the admission decision.

## Pseudocode
```text
START
INPUT age, accompanied_by_adult, valid_ticket
IF (age >= 13 OR accompanied_by_adult) AND valid_ticket THEN
    OUTPUT "Admission allowed"
ELSE
    OUTPUT "Admission denied"
END IF
END
```

## Diagram
![Admission flowchart](admission_flowchart.svg)

## Example evaluations
| Age | Adult | Ticket | Result |
| --- | --- | --- | --- |
| 13 | No | Yes | Allowed: age boundary is inclusive |
| 12 | No | Yes | Denied: age/accompaniment condition fails |
| 12 | Yes | Yes | Allowed: adult accompaniment qualifies |
| 20 | No | No | Denied: everyone requires a valid ticket |

Run the optional executable demonstration from the repository root with `python3 Tutorial_1/admission.py`.
The existing `HelloWorld.py` is retained as earlier practice, but it does not answer this scenario.
The source drawing labels this Tutorial 1 and requests `w2_tutorial.md`; its reference to “tutorial 2 activity” appears inconsistent with the title. This answer follows the displayed movie scenario.
