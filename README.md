# goit-algo2-hw-02

Algorithms homework: **divide and conquer** (min/max) and **greedy** (3D print queue).

## Task 1 — Min / Max (Divide and Conquer)

`find_min_max(arr)` in `src/find_min_max.py`:

- Accepts a list of numbers of any length
- Recursively splits the array and merges `(min, max)` from halves
- Returns `(minimum, maximum)`
- Time complexity: **O(n)**

## Task 2 — 3D Print Queue (Greedy)

`optimize_printing(print_jobs, constraints)` in `src/optimize_printing.py`:

- Sorts jobs by priority (`1` = highest — thesis/coursework, `2` = lab, `3` = personal)
- Groups jobs into batches without exceeding `max_volume` or `max_items`
- Batch duration = **max** `print_time` in the batch
- Uses `PrintJob` and `PrinterConstraints` dataclasses

**Output format:**

```python
{"print_order": ["M1", "M2", ...], "total_time": 360}
```

**Input:** list of job dicts (`id`, `volume`, `priority`, `print_time`) and constraints (`max_volume`, `max_items`).

## Project layout

```
src/
  find_min_max.py      # Task 1
  optimize_printing.py # Task 2
  test_printing.py     # demo scenarios
tests/                 # pytest
main.py                # run both tasks
```

## Run

```bash
pip install -r requirements.txt
python main.py
pytest
```

## Expected results (Task 2)

Constraints: `max_volume=300`, `max_items=2`.

| Test | Print order | Total time |
|------|-------------|------------|
| Same priority | `M1`, `M2`, `M3` | 270 min |
| Mixed priorities | `M2`, `M1`, `M3` | 270 min |
| Volume limits | `M1`, `M2`, `M3` | 450 min |
