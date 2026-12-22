# 6. Five-minute demo

Start the app and choose **Sunrise Family Clinic**.

| Time | Do | Say |
|---|---|---|
| 0:00 | Show the empty queue | "Every front desk answers the same questions all day. This does the first pass, and a person decides." |
| 0:30 | Click the appointment sample and open **Source** | "It chose the team, found the policy and drafted the reply. The reviewer can check the source." |
| 1:15 | Click the bill sample | "The phone number was removed before anything was stored or drafted." |
| 1:45 | Click the acupuncture sample | "There is no policy for this, so it does not guess." |
| 2:15 | Click the chest pain sample | "This goes to the top with fixed, approved wording. No AI writes it." |
| 2:45 | Edit a draft and approve it | "Nothing leaves without this click." |
| 3:15 | Switch to **City of Riverbend** and try a sample | "New customer, new industry, same code. Only a folder changed." |
| 4:00 | Run `python -m evals.run_evals` | "My tuned tests were perfect on urgent messages. My held-out set caught 3 of 9. That is why the rollout plan blocks go-live until it is fixed." |

## Questions to expect

**Why not let it send automatically?** A wrong answer from a clinic or city office costs more than a few seconds of review. The share sent unchanged shows when that is worth revisiting.

**Why no vector database?** Each customer has fewer than 10 policy sections. Keyword search is enough to start, and the held-out misses show exactly when to test embeddings.

**What would you build next?** Better urgent detection, then login.
