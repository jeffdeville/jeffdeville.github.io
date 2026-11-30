---
title: How the in-game grader decides a lesson is done
dek: Why “it passed in the editor” wasn’t good enough for a kid watching their world.
project: redstone-academy
tags: [education, minecraft]
poster_figure: true
figure_caption: The learner’s edit (left) and the world it changes (right). Placeholder until an owner‑cleared capture exists.
draft_notice: Draft · proposed copy for Jeff to edit
---
When a learner finishes Lesson 3, they don’t care that their code compiles. They care that the door opens. So in Redstone Academy a lesson isn’t complete until the world they’re standing in says it is.

## Two places a check could live

The easy place is the editor: run a test against the learner’s file and show a green tick. It’s instant. It’s also wrong in every way a kid notices — the pack may not have deployed yet, the world may still be running the old code, the server may have restarted halfway through.

## Grading the revision that’s actually running

Every save takes one path. The project’s queue validates the packs, stops the world, installs them, starts it again and records which revision went live. The grader lives inside the game, and before it checks anything it confirms it is looking at that same revision.

```
save → validate packs → stop world → install → start
     → grader confirms revision → grade → lesson ✓
```

> A kid should never be told “you did it” while their world says otherwise.

## What it cost, and what it bought

It costs a few seconds per check and far more plumbing than a unit test. It bought trust in the tick mark — and a safety net: when a deploy fails, the last verified packs come back without touching the world the learner built.

[WHAT’S NEXT — one paragraph from Jeff]
