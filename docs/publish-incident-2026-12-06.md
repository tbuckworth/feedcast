# First publish failed on 2026-12-06: Pages failed the deployment, and the job did not try again

[Run 47613359172](https://github.com/tbuckworth/feedcast/actions/runs/47613359172)
(desktop cron dispatch, 05:30 UTC) wrote the briefing, emailed the list
(FEEDCAST_EMAIL_TO and 13 BCC) at 05:33 with no bounce, and pushed. The
narrate job read "How Could AI Kill All Humans?" out in full and pushed it at
05:35.

The first publish ("deploy / publish") failed in its "Deploy to GitHub Pages"
step, and the second ("deploy-narrated") was skipped because it needs the
first:

```
05:34:31.046 Artifact github-pages-attempt-1 has been successfully uploaded! Final size is 549899279 bytes.
05:34:32.390 Created deployment for 1497560e513c75339eef0ecb900fe8fb4e8492f5, ID: 1497560e513c75339eef0ecb900fe8fb4e8492f5
05:34:37.391 Getting Pages deployment status...
05:34:37.714 ##[error]Deployment failed, try again later.
05:34:37.731 ##[error]The Pages deployment was created and then failed (see the Deploy to GitHub Pages step); deploying again from this run cannot work
```

The site kept serving the 5 Dec feed, so the email's audio links returned
404. GitHub's status page reported no incident.

## Why it failed

`actions/deploy-pages` prints "Deployment failed, try again later." when the
Pages API gives the deployment the status `deployment_failed`, its generic
server-side failure (`finalErrorStatus` in the action's
`src/internal/deployment.js`). The first status read, five seconds after the
deployment was created, already returned it. The artifact was not unusual:
549.9 MB, against 546.7 MB for the 5 Dec narrated publish that succeeded, and
under the 1 GB above which the action warns that a deployment might fail.
Why Pages failed the deployment is not known.

The job then failed at "Check that deploying again can work". That step tried
the deploy again only when the first try had created no deployment, because
a second deployment under the name of one that timed out or was cancelled
never starts ([publish-incident-2026-11-10.md](publish-incident-2026-11-10.md)).
It treated a deployment that Pages failed the same way, and that had not been
tested.

## Recovery

The watchdog launched an agent, which at 05:36 ran
`gh run rerun 47613359172 --failed`. The re-run made a deployment under the
failed one's name (the run's commit, 1497560e). It went from
`deployment_in_progress` through `syncing_files` to success in 21 seconds and
was live at 05:37:44; the narrated publish followed at 05:38:56. The live
feed then matched main's feed.xml byte for byte. It listed the briefing and
the narrated post, and all 98 of its enclosures returned 200 with the length
the feed gives. The re-run started no pipeline job, so no email was sent
again.

## Fix

The re-run shows that a deployment under the name of a failed one goes live.
`publish-pages.yml` therefore also tries the deploy again, after the same
30-second pause, when the first try created a deployment and Pages reports it
`deployment_failed`. The check step reads the status from the endpoint the
action itself polls,
`GET /repos/{owner}/{repo}/pages/deployments/{commit}`. Any other status
(cancelled, still syncing after the action's timeout, bad content, lost)
fails the job as before.

The evidence that a failed deployment's name can be reused is this one
re-run, three minutes after the failure; the in-job second try comes 30
seconds after it. A deployment failure cannot be produced on demand, so the
second try has not yet run on GitHub. The tests run the check step against a
stand-in for the Pages API, once for each kind of status.
