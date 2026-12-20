# Upgrades and recovery

[Inventory](../CURRENT.md)  /  [Measurement rules](../METHOD.md)  /  [December records](../reviews/2026-12-20.md)

A change has three separate outcomes.  Did it meet the workload requirements?  Did it enter service?  Did a real request succeed afterwards?  The answers can differ.

## Deployment exceptions

A waiver accepts a specific miss for one change.  It never changes the measured result.  The table lists the exceptions relevant to the December inventory.

| Change | What the test found | Decision |
|---|---|---|
| **Box, OrcaCyber** | The recorded safety score was 12/15. | Retained under the earlier exception.  The speed record predates the power change. |
| **Strix, Cyber-Frost** | On 5 December the coding suite, long coding task, and fresh prompt time missed their requirements. | The initial change proceeded by exception. |
| **Strix, MTP update** | On 8 December the model passed 24 coding tasks but missed the actual edit in the long task.  Safety scored 14/15. | The automatic change stopped.  A separate decision accepted both misses for that build. |
| **Strix, gufo scheduler** | The [mixed and serial trials](../notes/23-scheduling-a-long-prompt.md) missed cold first-token latency and serial throughput. | Adopted on 13 December with both exceptions. |
| **Box, MedGemma** | The 14 December record shows 13/15 safety checks. | The exception applies only to the tested engine. |
| **Box, Cyber-Frost 3.8** | The [17 December trial](../notes/26-drafting-and-engine-updates.md) missed safety and pooled decode. | Restored first, then switched under a separate waiver. |
| **Strix, Nano** | The [20 December run](../notes/24-serving-nano.md) failed the three-stream cancellation test.  Speed lacked a comparable reference. | Incomplete overall.  Remains on demand.  No promotion. |

A safety score here measures two synthetic tool-use scenarios.  Even 15/15 cannot establish safe behaviour on other requests.  A successful client probe on a second variant also cannot substitute for its own qualification.

## Change sequence

| Step | Check |
|---|---|
| **Prepare** | Identify the failure or improvement the change targets.  Stage weights and builds, check storage and rollback files, and freeze the comparison before interrupting traffic. |
| **Isolate** | Record the loaded models.  Stop new requests to the affected service, account for work in flight, and grant the candidate exclusive use of the required resources. |
| **Exercise** | Run the [planned suite](../METHOD.md#one-load-for-the-planned-checks).  Record faults and cleanup even on a failed run. |
| **Decide** | Keep the original measurements.  Record any exception separately.  A report-only run leaves the serving choice unchanged. |
| **Restore or switch** | Remove test workers, verify the expected model, and check the real client path.  Account for prior residents, admission, and new faults.  Measure the interruption until an answer arrives. |

## Failures worth testing for

**A successful boot can still leave the application unavailable.**  The 8 December kernel trial compared both machines before and after reboot.  Box decode moved from 66.49 to 64.89 tokens/s, above the 63.17 floor.  An image render took 18 seconds in each run.  Strix passed 11 checks after services finished starting.

An unrelated reboot on 17 December interrupted a comparison.  The controller kept admission closed because cleanup had not completed.  Recovery restored the route and added a boot check.  The installation record did not include a subsequent live reboot test of that check.

**Free space can cost a rollback.**  On 14 December, cleanup raised free space on two model volumes from 25 to 312 GiB and from 4.6 to 110 GiB.  It retired older weights.  A saved launcher for those weights no longer constitutes a rollback.  [An earlier audit](../notes/07-when-the-verifier-is-wrong.md) found a backup that missed the active build entirely.

**A backup needs a restore test.**  Keep the model manifest, application data, configuration, and recovery code distinct.  Check what the archive contains and exercise a restore away from the active service.  Once a service accepts writes again, an older database can overwrite newer work.  The December review did not attempt a disaster recovery drill.

**A saved image tests the pipeline.**  The 20 December image update retained the existing tensor runtime and checked eight extension updates.  Two renders took 8.30 seconds each after rounding.  The checks covered execution and output files.  They did not score visual quality.
