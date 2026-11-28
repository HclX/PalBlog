---
layout: page
title: 荷花迷阵复盘
---

# Retrospective: why I got stuck in the lotus-pad maze (Ch1)

Scope: what went wrong in my *approach*, and a reusable method for next time.
Deliberately contains no maze layout, coordinates, pad IDs or solution path.

## What went wrong

1. **Wrong mental model, never tested.** I assumed the movable pads were fixed
   teleport pairs. In fact they are stateful (a pad carries you across and then
   stays on the far side). Every algorithm I wrote rested on the wrong model, so
   none of them converged. I should have checked the model with one cheap,
   controlled experiment (ride once, re-list where the pad now is) before writing
   any automation.

2. **Over-trusting high-level navigation.** `goto`/`talk` pathfinding silently
   uses movement triggers along the route. In a puzzle where those triggers *are*
   the puzzle state, every "harmless" probe changed the state, undid progress, and
   made results look random (the "bounce" between two spots). In a puzzle, use
   low-level moves (direction steps and one deliberate trigger at a time) and
   treat high-level helpers as state-changing actions.

3. **Throwing search at it instead of looking.** I wrote three successively more
   elaborate scripted searches (greedy, graph-learning, random walk) before
   spending ~400 tokens on one screenshot. One picture of the goal area answered
   the key question ("which movable piece touches the goal?") straight away.

4. **Goal checks too sparse.** The random explorer only checked the goal every N
   moves, so it reached the goal and then walked away again. Check the goal after
   **every** move.

5. **No time box.** Scripts could loop for minutes. (The user had to point this
   out.) Every automated loop needs a wall-clock timeout and must report what it
   learned, not just "failed".

6. **Sunk-cost drift.** I kept tuning automation long after it was clear the
   problem was understanding, not compute. Rule: after 2 failed automated
   attempts, stop and build understanding (observe, write down the model).

## The approach that worked (use this next time)

1. **Classify the puzzle first.** Static maze, or stateful (movable/toggleable
   pieces)? If any object's position or state changes after you interact with it,
   it's stateful: plan over *states*, not just positions.
2. **Use the reachability view.** The text `map` marks cells reachable on foot
   from where you stand versus visible but unreachable. That splits the area into
   regions without moving.
3. **Reason backward from the goal.** Find the region that contains the goal,
   then the movable connector that touches it, then which side that connector is
   docked on right now, then how to reach that side. Usually only 2–4 hops.
4. **One cheap screenshot per decision point**, not per step: when the text map
   is ambiguous about which pieces touch which landmass.
5. **Move with primitives inside the puzzle.** Direction steps plus explicitly
   riding a connector, then re-observe. Avoid auto-pathing calls that may use
   connectors on their own.
6. **Log every transition** (which connector → where you landed → what's now
   reachable). It doubles as the state map and stops loops.
7. **Exit-and-re-enter is a legitimate reset of your position** (not of puzzle
   state). It's useful for getting back to a known starting region without a save
   load.
8. **Time-box automation** (≤60–120 s), check the goal after every action, and
   print a compact summary of what was learned.

## Cost note
Roughly 40% of Chapter 1's tool calls went to this maze. Following the method
above it should take about 10–15 calls.
