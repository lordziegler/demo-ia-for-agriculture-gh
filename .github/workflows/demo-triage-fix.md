---
name: Demo triage and fix
description: Triage a labeled issue, reproduce the bug, and propose a focused fix.
on:
  issues:
    types: [opened, labeled]
permissions:
  contents: read
  issues: read
safe-outputs:
  create-pull-request:
    title-prefix: "[agent] "
    labels: [agentic-demo]
---

# Triage and fix the reported issue

Run only for issues carrying the `agentic-demo` label. Read the issue and inspect the source and tests before changing code.

For the known fertilizer-dose bug, reproduce the case where `soil_available_kg_ha` is greater than `crop_demand_kg_ha`. The correct dose must be `0.0`, never a negative value. Make the smallest change that fixes the root cause and add a focused regression test. Preserve the existing input validation and behavior for valid deficits.

Run the unit tests. If the issue is unrelated, unclear, or cannot be reproduced, do not change code; instead summarize the evidence and what information is needed. For a verified fix, create a pull request describing the issue, the change, and test results. Do not push directly to the default branch.
