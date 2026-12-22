# 7. CI/CD with GitHub Actions

The workflow is [`.github/workflows/capstone.yml`](../../.github/workflows/capstone.yml). It runs only when files in `Capstone-Project` or the workflow itself change.

| Event | What runs |
|---|---|
| Pull request | Tests, evals, Docker build |
| Push to `main` | The same checks, then a Cloud Run deploy if GCP is set up |
| Manual | **Actions → Capstone CI/CD → Run workflow** |

The evals are a release gate: if a change to a customer pack drops a score below its gate, nothing deploys.

## Set up the deploy (one time)

GitHub signs in to Google with Workload Identity Federation, so no service account key is stored in GitHub.

**1. Deploy once by hand.** This enables the services and creates the build storage that later deploys reuse. Follow "Deploy to Google Cloud Run" in the [README](../README.md).

**2. Create the deploy identity.** In [Google Cloud Shell](https://shell.cloud.google.com), replace `YOUR_PROJECT_ID` and run:

```bash
PROJECT_ID=YOUR_PROJECT_ID
REPO=Adityalolla04/Full-Stack-AI-Engineer
PROJECT_NUMBER=$(gcloud projects describe "$PROJECT_ID" --format='value(projectNumber)')
SA="github-deployer@$PROJECT_ID.iam.gserviceaccount.com"

gcloud config set project "$PROJECT_ID"
gcloud services enable iamcredentials.googleapis.com sts.googleapis.com
gcloud iam service-accounts create github-deployer --display-name "GitHub Actions deployer"

for ROLE in roles/run.admin roles/iam.serviceAccountUser roles/cloudbuild.builds.editor \
            roles/artifactregistry.writer roles/storage.admin roles/serviceusage.serviceUsageConsumer; do
  gcloud projects add-iam-policy-binding "$PROJECT_ID" --member "serviceAccount:$SA" \
    --role "$ROLE" --condition None --quiet > /dev/null
done

gcloud iam workload-identity-pools create github --location global --display-name "GitHub"
gcloud iam workload-identity-pools providers create-oidc github-provider \
  --location global --workload-identity-pool github \
  --issuer-uri "https://token.actions.githubusercontent.com" \
  --attribute-mapping "google.subject=assertion.sub,attribute.repository=assertion.repository" \
  --attribute-condition "assertion.repository == '$REPO'"

gcloud iam service-accounts add-iam-policy-binding "$SA" --role roles/iam.workloadIdentityUser \
  --member "principalSet://iam.googleapis.com/projects/$PROJECT_NUMBER/locations/global/workloadIdentityPools/github/attribute.repository/$REPO"

echo "GCP_PROJECT_ID      = $PROJECT_ID"
echo "GCP_SERVICE_ACCOUNT = $SA"
echo "GCP_WIF_PROVIDER    = projects/$PROJECT_NUMBER/locations/global/workloadIdentityPools/github/providers/github-provider"
```

The attribute condition means only this repository can use the identity.

**3. Add the variables to GitHub.** Go to **Settings → Secrets and variables → Actions → Variables** and add the three values printed above. Optionally add `GCP_REGION`; the default is `us-central1`. These are identifiers, not passwords, so they go under Variables.

**4. Optional: approve each deploy.** Go to **Settings → Environments → production** and add yourself as a required reviewer. Each deploy will then wait for your click, the same human-approval idea the app uses.

**5. Push to `main`.** The run summary shows the live URL, and the smoke test checks `/health`.

## If it fails

| Symptom | Likely cause |
|---|---|
| Tests or evals fail | The change broke behaviour or lowered a score. Run the same command locally. |
| `deploy` shows as skipped | `GCP_PROJECT_ID` is not set, or the run was not on `main` |
| Permission denied while authenticating | The repository name in step 2 must match GitHub exactly, including capital letters |
| Permission denied while deploying | The error names the missing role. Add it with `add-iam-policy-binding`. |
| Smoke test fails | Check **Cloud Run → frontdesk → Logs** in the Google Cloud console |
