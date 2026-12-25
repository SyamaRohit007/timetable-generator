# Timetable Generator

A command-line tool, written in Python, that builds a weekly study timetable by fitting a student's study targets around their fixed commitments.

**Status:** planning. Git practice done.

## Who it's for

Students with a fixed weekly routine of classes, meals, workouts and activities who need to fit study time for several subjects around it. Every student's week is different, so the tool takes the user's own data instead of assuming a standard routine.

## Input

- **Fixed commitments** for each day, entered as `day, start, end, label` in 24-hour `HH:MM` time. They are saved to a file so the user enters them only once. The user can add, remove and view entries. Overlapping entries are rejected.
- **Weekly study targets.** Each target has a subject, hours per week and a priority (1 is highest).

## Output

A time-by-time text table for each day of the week, shown on screen and saved to a file.

## Version 1 scope

- One week at a time.
- The day is divided into 30-minute slots.
- Slots not taken by fixed commitments are filled with study blocks using two rules:
  1. **Priority first:** the highest-priority subject gets the earliest free slots of the day.
  2. **Spread out:** a subject gets at most one study block per day, so every subject appears across the week.

## Not in version 1 (ideas for later)

- Graphical interface or app
- Automatic re-planning when a day goes wrong, including deciding what to cut
- Several plan variants for the user to choose from
- Saved profiles for different phases, such as exams and holidays
- A rule that gives heavy class days fewer study slots
- Multiple users and privacy controls
- Storing data in a database
- AI-based suggestions

## Sample data (for testing)

Fixed commitments:

```
Wed, 06:00, 07:00, workout
Wed, 08:50, 13:15, classes
Wed, 13:15, 14:05, lunch
Wed, 14:05, 15:45, classes
Wed, 16:30, 17:30, badminton
Wed, 22:30, 22:45, journaling
```

Study targets (subject, hours per week, priority):

```
DSA, 3, 1
DAA, 2, 2
OS, 4, 3
```