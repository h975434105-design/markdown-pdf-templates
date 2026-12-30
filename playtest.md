# Comet Run playtest handoff

Build 0.7 | Fictional QA data | Owner: playtest lead

## How to replay

Launch with Space or tap. Collect three stars, pause once, then land.
Record the first failing ID and the visible result before restarting.

```js
function canLand(stars, paused) {
  return stars >= 3 && !paused;
}
```

## Controls and level checks

Run each check with a keyboard, touch input and a gamepad.
The final column contains sample results. Replace them with your own.

| ID | Input | Expected behavior | Status |
| --- | --- | --- | --- |
| QA-001 | Keyboard | Start opens level one | PASS |
| QA-002 | Touch | Start opens level one | PASS |
| QA-003 | Gamepad | Start opens level one | PASS |
| QA-004 | Keyboard | Launch fires once per press | PASS |
| QA-005 | Touch | Launch fires once per press | PASS |
| QA-006 | Gamepad | Launch fires once per press | PASS |
| QA-007 | Keyboard | Left stops at boundary | PASS |
| QA-008 | Touch | Left stops at boundary | PASS |
| QA-009 | Gamepad | Left stops at boundary | PASS |
| QA-010 | Keyboard | Right stops at boundary | PASS |
| QA-011 | Touch | Right stops at boundary | PASS |
| QA-012 | Gamepad | Right stops at boundary | PASS |
| QA-013 | Keyboard | First star adds one point | PASS |
| QA-014 | Touch | First star adds one point | PASS |
| QA-015 | Gamepad | First star adds one point | PASS |
| QA-016 | Keyboard | Star cannot be taken twice | PASS |
| QA-017 | Touch | Star cannot be taken twice | PASS |
| QA-018 | Gamepad | Star cannot be taken twice | PASS |
| QA-019 | Keyboard | Pause freezes the timer | PASS |
| QA-020 | Touch | Pause freezes the timer | PASS |
| QA-021 | Gamepad | Pause freezes the timer | PASS |
| QA-022 | Keyboard | Resume preserves the score | PASS |
| QA-023 | Touch | Resume preserves the score | PASS |
| QA-024 | Gamepad | Resume preserves the score | PASS |
| QA-025 | Keyboard | Muted sound stays muted | PASS |
| QA-026 | Touch | Muted sound stays muted | PASS |
| QA-027 | Gamepad | Muted sound stays muted | PASS |
| QA-028 | Keyboard | Focus loss pauses the level | PASS |
| QA-029 | Touch | Focus loss pauses the level | RETEST |
| QA-030 | Gamepad | Focus loss pauses the level | PASS |
| QA-031 | Keyboard | Full screen keeps HUD visible | PASS |
| QA-032 | Touch | Full screen keeps HUD visible | PASS |
| QA-033 | Gamepad | Full screen keeps HUD visible | PASS |
| QA-034 | Keyboard | Restart resets star count | PASS |
| QA-035 | Touch | Restart resets star count | PASS |
| QA-036 | Gamepad | Restart resets star count | PASS |
| QA-037 | Keyboard | Collision costs one life | PASS |
| QA-038 | Touch | Collision costs one life | PASS |
| QA-039 | Gamepad | Collision costs one life | PASS |
| QA-040 | Keyboard | Respawn clears velocity | PASS |
| QA-041 | Touch | Respawn clears velocity | PASS |
| QA-042 | Gamepad | Respawn clears velocity | PASS |
| QA-043 | Keyboard | Locked gate rejects two stars | PASS |
| QA-044 | Touch | Locked gate rejects two stars | PASS |
| QA-045 | Gamepad | Locked gate rejects two stars | PASS |
| QA-046 | Keyboard | Third star opens the gate | PASS |
| QA-047 | Touch | Third star opens the gate | PASS |
| QA-048 | Gamepad | Third star opens the gate | PASS |
| QA-049 | Keyboard | Pause blocks landing | PASS |
| QA-050 | Touch | Pause blocks landing | PASS |
| QA-051 | Gamepad | Pause blocks landing | PASS |
| QA-052 | Keyboard | Exit shows the final score | PASS |
| QA-053 | Touch | Exit shows the final score | PASS |
| QA-054 | Gamepad | Exit shows the final score | RETEST |
| QA-055 | Keyboard | Replay starts a fresh level | PASS |
| QA-056 | Touch | Replay starts a fresh level | PASS |
| QA-057 | Gamepad | Replay starts a fresh level | PASS |

## Retest notes

- **QA-029** Switch to another app, wait five seconds and resume. Compare the timer.
- **QA-054** Exit with the gamepad. Check that the score screen shows all three stars.

Record the build ID next to each retest before sharing the next handoff.
