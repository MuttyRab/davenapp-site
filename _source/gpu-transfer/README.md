# Getting pictures off a rented machine

**What went wrong (24 December 2026, instance 67731824):** the card made the pictures of the Premium shelf in minutes, and none of the 99 came back. The worker sent archives of 64 to 72 MB in one HTTP/2 upload each; the store answered HTTP 500 once and broke the connection twice (`PROTOCOL_ERROR`), every retry began again from nothing, the log said nothing while it tried, and the first check of the way out had only been a few bytes long. The 5.7 MB benchmark archive had gone through at once.

**What `xfer.py` does instead**

- Parts of 5 MB at most, over HTTP/1.1. Each part stands alone and is read back and compared before it counts.
- What has arrived is written down at once (`state/sent.jsonl`): a stopped or killed run goes on where it was. `get` fetches only what is missing or damaged and checks every file's SHA-256.
- A new `INDEX` link in the log after the first part and at least every eighth, so that a batch that breaks off can be fetched as far as it came.
- A transfer that stands still for 40 seconds is given up. After 10 minutes in which nothing gets through, or a refusal (HTTP 4xx), it ends with code 3. The worker then **stops** its machine and keeps the disk.
- `probe` sends one part of the real size there and back before anything is rendered or paid for, and refuses a machine that needs more than a minute for it.
- No more than 8 uploads a minute (the store allows 10).

**Tried:** `python3 test_xfer.py` runs it against a store that answers 500, drops connections, cuts off and damages files, kills it half way, and stops answering altogether. Over the real store: 28 pictures, 27 MB, out in 14 seconds and back, all identical.

**Privacy:** the store is public to whoever has a link; links live 24 hours. Only pictures that will be on the public site may go this way, never keys or private files. For anything private use the rental company's own copy (`vastai copy`), run by the account's owner.

**Before the next rental:** pin the commit, run `test_xfer.py` and the worker's rehearsal (`TEST=1 TINY=1`), and leave the machine only when its log shows the probe's line.

## When the store refuses (24 December, HTTP 429 after 13 of 48 parts)

The store takes 10 uploads a minute, 50 an hour and 200 a day from one address (its own documentation, read on 24 December); 34 parts, their indexes and retries reached the 50. `xfer.py` keeps count since then. 137 of the 394 pictures arrived; everything it finished is on its disk. That machine must not be started again: its old worker would delete it (see `../gpu-holiday/README.md`). It can be read while it is stopped:

- `vastai execute 67755009 'ls -R /root/days/out/full'` lists what is there.
- Cloud Copy (the button on the machine's card, or `vastai cloud copy`) sends a folder to Google Drive, Dropbox, S3, Backblaze or a Hugging Face bucket while the machine stays stopped. Give it a key that opens one bucket only, in Vast's own settings, nowhere else.
- `fetch18.py <address>` then takes what is missing from the public address, several pictures at a time.

Next time the worker should send to such a bucket from the start, and keep the anonymous store as the second way.
