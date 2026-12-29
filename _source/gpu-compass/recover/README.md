# The compass's full-size originals: recovery only

Takes the original PNGs of the compass film off a **copy** of a stopped machine's folder. Renders nothing, needs no graphics card, and has no line that deletes a machine or a source file.

**What is safe already:** all 194 pictures as AVIF masters at the width the site draws them (`_source/masters/compass`), and four of the 194 originals at full size (`HAVE.txt`: the first and the last of each film). **What is only on the stopped disk:** the other 190 originals, 1920x1080 and 1080x1620, about 485 MB. The site does not need them; they are the source for any larger or differently cut version. Lost, they would be about 23 minutes of rendering on the same kind of card (`full.txt`).

## The steps

1. Any cheap, reliable **Docker** machine: `ubuntu:24.04`, 12 GB of disk, at least 100 Mbit/s both ways, Docker arguments as below. Not a VM.
2. When its log says `ready for the copy`, in Vast's own copy window: from **67813766** `/root/compass/out/png/` (with the last `/`) to the new machine `/rescue/png`. 67813766 stays stopped.
3. Nothing more. The worker waits up to 18 minutes for all 194, and holds every one to the SHA-256 that the card itself wrote down when it made them (`ALL.sha256`, out of the card's own `MANIFEST.sha256`). One missing file or one other byte: it is named in the log, nothing is sent, the machine stops.
4. Otherwise the 190 go out as they are, no new compression: 16 MB a part, each read back and compared, about 37 uploads (the store allows 50 an hour). The source files are hashed once more at the end. The log ends with `FINAL INDEX <link>` (72 hours).
5. It stops itself, after 28 minutes at the latest. Started again, it goes on where it was.
6. `bash get.sh <FINAL INDEX link> <folder> <folder with the four>`: fetches them and holds all 194 to the same list. Only **THE DISK IS NOT NEEDED ANY MORE** means that 67813766 and the new machine may go, and only their owner deletes them.

`recover.in` is the source; `mkrecover.sh <commit>` writes `recover.sh` with that commit and the SHA-256 of each file it fetches. `rehearse.sh` runs all of it here: slow arrival, a folder copied into itself, two files missing, one other byte, a cut-off file, nothing copied, the time limit, a kill half way, a store that says no. `FULL=1 rehearse.sh`: 194 files as large as the real ones.

**Cost.** The test took 4 minutes from start to finish without Vast's copy; allow 10 to 20, never more than 28. Traffic, charged by the byte on both machines: 0.49 GB out of the old disk, 0.49 GB into the new one, 0.48 GB out to the store and 0.48 GB back for the comparison, about 2 GB in all. So at $0.10 an hour and $20 a TB: about $0.03 for the time and $0.04 for the traffic. Look at both traffic prices of the offer before renting; at $0.10 an hour or less and $40 a TB or less it stays under $0.15. Both stopped disks go on costing storage until their owner deletes them.

Pinned at `295000f96d5b62f3d3abfc79b6ea3053c02eb172`. Docker arguments (225 characters):

    bash -c 'apt-get update -qq;apt-get install -yqq curl;curl -fsSLo /r --retry 9 https://raw.githubusercontent.com/MuttyRab/davenapp-site/295000f96d5b62f3d3abfc79b6ea3053c02eb172/_source/gpu-compass/recover/recover.sh&&bash /r'

Run on 25 December in a bare Ubuntu 24.04 with exactly these arguments, 194 made-up files of 2.55 MB under the real names, and the real store: everything sent and read back 4 minutes after the start, no upload repeated, fetched here in 1 minute, 194 of 194 the same byte for byte. Not tried: Vast's copy window from this disk, and this script's own stop on a rented machine (it is the one `gpu-holiday/recover.sh` used, which did stop).
