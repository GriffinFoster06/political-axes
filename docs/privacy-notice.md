# Privacy notice and consent

This is what the site actually does. The wording people see is on the
"Before you start" screen (`renderHowTo` in `app/src/app.js`).

## What people are told

> Save my answers anonymously to help improve the quiz (18 or older only).
> They're stored under a random code, with no name, email or IP address.
> Leave this unticked and they stay on this device.

The box is unticked by default. It appears only when the site can save
answers (hosted with `submitUrl` set); opened as a local file, nothing is
ever sent and the box isn't shown.

## What happens

- **Unticked (default):** nothing leaves the device. The results page says so
  and offers a "Save anonymously" button for people who change their mind.
- **Ticked:** the finished quiz is sent once to `/api/submit` and stored in
  Netlify Blobs under a random response id. The results page shows an
  8-character code; giving that code to the person who shared the quiz is how
  someone gets their answers deleted.
- **Under 18:** if someone picks "Under 18" for age, nothing is saved even if
  the box was ticked, and results-page feedback isn't sent either.

## What's stored

Answers, optional broad demographics (age range, region, education and so
on), time spent per question, and the optional results-page feedback. No name,
email, account or IP address.

The save endpoint limits each visitor to 20 saves an hour. It counts
visitors by a salted SHA-256 hash of the IP address (salt: the `RATE_SALT`
environment variable); the IP itself is never written anywhere, and the
counters are cleared after the hour. Netlify's own request logs are outside
the quiz's control; see Netlify's privacy policy.

## Who can read it

Only someone with the `EXPORT_KEY` set in Netlify. The export endpoint takes
the key in an `Authorization: Bearer` header (never the URL) and returns
pages of up to 500 responses.

## Engineering checklist

- [x] No accounts, no email, no names.
- [x] Opt-in consent, unticked by default; local-only when unticked.
- [x] Nothing saved for anyone who says they're under 18.
- [x] No IP addresses stored; rate limiting by salted hash, cleared hourly.
- [x] No analytics or cookies.
- [x] Export key in a header, compared in constant time.
- [x] Deletion by code: find the blob under `responses/<date>/<rid>` whose
      `code` field matches and delete it in the Netlify Blobs dashboard.
- [ ] If anonymized data is ever published, every reported combination of
      demographics should have at least 10 people.
