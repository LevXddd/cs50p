# CS50P · Regular expressions

Selected Python exercises from week 7 of [CS50’s Introduction to Programming with Python](https://cs50.harvard.edu/python/). This is a partial collection of coursework. The [fwtriage final project](https://github.com/LevXddd/fwtriage) lives in its own repository.

| Exercise | Focus | Example |
| --- | --- | --- |
| [NUMB3RS](wk7/numb3rs/numb3rs.py) | Match four decimal fields and check each octet | `192.0.2.1` → `True` |
| [Watch on YouTube](wk7/watch/watch.py) | Extract an embedded video ID from an iframe | `youtube.com/embed/abc123` in an iframe → `https://youtu.be/abc123` |
| [Working 9 to 5](wk7/working/working.py) | Parse a time range and handle noon and midnight | `9 AM to 5 PM` → `09:00 to 17:00` |

## Run an exercise

Use Python 3.12 or later. Run these commands from the repository root and enter a value at the prompt.

```sh
python3 wk7/numb3rs/numb3rs.py
python3 wk7/watch/watch.py
python3 wk7/working/working.py
```

## Run the tests

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q wk7
```

Tests cover invalid octets, time boundaries and embedded video links. These exercises use constrained input formats. The iframe pattern handles only a subset of HTML.
