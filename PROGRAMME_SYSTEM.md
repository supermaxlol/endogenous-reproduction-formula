# Programme control system

Shehzad Ahmed, 15 December 2026.

This document records the control system now used to run the programme:
formal work, real-data studies, and documentation. It exists because
status was once reported from memory, a broad task ran for 35 minutes
without a checkpoint, and two lanes had no active owner for over two
hours. The remedy is mechanical checks, not better intentions.

## Principles

1. **One owner per lane.** The lanes are formal work, real-data work, and
   system/documentation. Two owners on one lane risks overwritten work
   and contradictory status, so a duplicate is flagged automatically.
2. **One status writer.** Exactly one owner writes the shared status.
   Others supply checkpoints; they do not edit status directly.
3. **Checkpoints, not memory.** Each owner records a checkpoint with
   done, running, blocked and next sections, headline numbers, and
   evidence references. The dashboard is generated from checkpoints
   only. Anything not checkpointed with evidence is not claimed.
4. **Detailed status by construction.** A checkpoint with an empty done,
   running, blocked or next section is rejected. One-line status cannot
   enter the system.
5. **Freshness.** A checkpoint older than 30 minutes while its lane is
   active is flagged stale. The owner checkpoints, narrows the task, or
   is replaced. A lane with no owner is a flag, never a quiet gap: when
   an owner finishes, the next narrow task starts immediately.
6. **Consistency checks.** Stage counts must sum to their total;
   per-file error counts must sum to the error total; a green verdict
   with recorded errors is rejected; timestamps must carry a timezone.
7. **Loop detection.** The same head with the same error total recorded
   three times is flagged as a loop. The response is to change approach,
   split the task, or narrow the owner, not to repeat the same round.
8. **Publish gate.** Nothing is published until each item is satisfied
   with an evidence reference: green full build, axiom audit, release
   check, manifest synchronised, documentation synchronised, identifier
   decision recorded, and author identity verified on the pushed
   commits. A bare claim of satisfaction without evidence is rejected.
9. **Honest labels.** Proved, partial, open and negative mean exactly
   what the checks earned. Drafted is not verified, verified is not
   integrated, and integrated is not published.

## How a status report is produced

The supervisor checks run first: ownership, status-writer uniqueness,
freshness, consistency and loop detection. Flags are reported verbatim.
The dashboard then shows, per lane, the owner, verdict, head, error
total, clean/failing/blocked/unknown counts, checkpoint age, and the
done, running, blocked and next sections with evidence. If a number is
a verified floor rather than a final recount, the checkpoint says so in
plain words.

## First run

Seeded on 15 December 2026 from last verified facts only, the supervisor
immediately flagged the formal-work checkpoint as 190 minutes old and
the real-data checkpoint as 205 minutes old, with the publish gate not
ready on six of seven items. That is the intended behaviour: the gap
that previously had to be discovered by asking is now visible in the
numbers, and the next actions follow from the flags.
