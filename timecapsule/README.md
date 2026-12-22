# The time capsule pages

Christmas 2026: Dad made each of you a mixtape. Each one carries a small NFC chip
and a printed QR code that open a web page with the songs on it.

| Mixtape | Address (never change it) | Songs file |
| --- | --- | --- |
| Arden | https://jeffdeville.com/timecapsule/2026-12-25-arden-playlist | `2026-12-25-arden-playlist.yaml` |
| Breccan | https://jeffdeville.com/timecapsule/2026-12-25-breccan-playlist | `2026-12-25-breccan-playlist.yaml` |

You don't need to be a programmer to keep these going. This page covers everything.

**The three things that matter most**

1. Keep paying for the domain name, `jeffdeville.com`. If it lapses, the chips and
   QR codes stop working, and someone else could buy it.
2. Never rename the two addresses above. They are on the chips and in print.
3. The song list is the real gift. Music services will come and go. The list also
   lives in `tracklist.txt` next to each page, readable on anything.

## Where everything is

| What | Where |
| --- | --- |
| The domain name | Namecheap (namecheap.com), as of December 2026 |
| The domain's DNS settings | DigitalOcean (digitalocean.com), as of December 2026 |
| The website and these files | GitHub: https://github.com/jeffdeville/jeffdeville.github.io, in the `timecapsule` folder |
| Passwords for all of these, and the **NFC chip password** | Jeff's password manager |

## Change a song, the note or a playlist link

1. Sign in to GitHub and open the `timecapsule` folder at the address above.
2. Open the songs file for the mixtape (it ends in `.yaml`) and click the pencil.
3. Make the change. Keep the quotes and the spaces at the start of each line.
   - A song looks like this. `album`, `year`, `father_song` and `note` are optional:

     ```yaml
       - number: 5
         title: "Son of Man"
         artist: "Phil Collins"
         album: "Tarzan soundtrack"
         year: 1999
         father_song: true
         note: "Anything you want to say about this song."
     ```

   - Songs count up from 1 with no gaps. If you add or remove one, renumber the rest.
   - Playlist links go between the quotes, such as `youtube_playlist: "https://..."`.
     A button shows up only when its link is filled in, so a dead link can be
     replaced, or emptied to remove the button.
   - `cover` names a picture in the mixtape's own folder, such as `cover.jpg`, and
     `cover_alt` describes it in words. The page shows it like an album cover.
   - A longer note from Dad looks like this:

     ```yaml
     note: |
       First line.

       A second paragraph.
     ```

4. Save ("Commit changes"). **The page has not changed yet.** It has to be rebuilt.

## Rebuild and publish

You need a computer with Git and Python 3 (a free download from python.org).
The first time, get a copy of the site:

```
git clone https://github.com/jeffdeville/jeffdeville.github.io.git
```

Then, each time, open a terminal in that folder and run these one by one:

```
git pull
python3 timecapsule/build.py
git add timecapsule
git commit -m "Update the mixtape pages"
git push
```

If something in a songs file is wrong, `build.py` names the line and changes nothing.
The site updates a minute or two after the `git push`. Open both addresses to check.

No computer handy? Ask any AI assistant or a friend who writes code to "edit the YAML,
run `timecapsule/build.py`, and push". That sentence is all they need.

## Renew the domain

- Sign in to Namecheap, find `jeffdeville.com` and check that **Auto-Renew is on** and
  the payment card is current. When these pages were made, the domain was paid up
  until **July 2027**.
- Renew for as many years as it allows (usually up to 10).
- Keep the registrar lock ("transfer lock") on.
- Make sure renewal emails go to an address somebody will still be reading in ten
  years, not a work address.
- Keep the DigitalOcean account open too. The domain's DNS records live there, and
  closing it breaks the addresses even when the domain is paid for. If you'd rather
  close it, first recreate the same records at Namecheap.

## Move to another host

GitHub is only where the pages happen to live. They are plain files, so any web host works.

1. Get the `timecapsule` folder: from GitHub, from a computer that has a copy, or from
   the newest `timecapsule` zip at
   https://github.com/jeffdeville/jeffdeville.github.io/releases.
2. Sign up with a host for static sites (Cloudflare Pages is one) or use any web server.
3. Upload it so that the folder is still called `timecapsule` at the top of the site.
   The songs files, `build.py`, `qr` and this README don't need to be uploaded.
4. In the host's settings, add `jeffdeville.com` as a custom domain and turn on HTTPS.
5. In the domain's DNS settings, point `jeffdeville.com` to the new host, using the
   values the host gives you. This moves the *whole* website, so move the rest of it
   too if you want to keep it.
6. Check both addresses, with and without a `/` on the end.

If one mixtape ever needs to send people straight to another page, replace its
`index.html` with a page that forwards there and also shows the link.

## Write the NFC chips

Buy **NTAG213** or **NTAG215** stickers. A phone app such as NXP TagWriter does the
writing. For each mixtape:

- [ ] Open the address on the phone first and check that it's the right page.
- [ ] Write **one NDEF record, type URI (link)**, with the full address from the table at
      the top, starting with `https://`. No text record, no app record, nothing else.
- [ ] Read the chip back and compare the address letter by letter.
- [ ] Tap it with a current **iPhone** (unlocked, no app open). The page should be offered.
- [ ] Tap it with a current **Android** phone (unlocked, NFC on). The page should open.
- [ ] Turn on **password protection for writing only**. Reading must stay open to everyone.
      Do **not** choose "lock" or "make read-only": that is permanent, and the chip could
      never be corrected.
- [ ] Save the password in Jeff's password manager as "Mixtape NFC chips", along with the
      name of the app used, since apps can turn the same password into different codes.
- [ ] Tap with both phones again, now that it's protected.
- [ ] Try to overwrite it without the password. It should refuse.
- [ ] Stick it in the mixtape, away from metal, and tap one last time in its final place.

NFC chips are rated to hold their data for about 10 years, so expect to replace them
some day. Write the same address to a new chip. The printed QR code should outlast them.

## The QR codes

Print each one at least 2 cm wide (3 cm is easier to scan), black on white, with the white
border left on. The address is printed underneath. Scan the finished print with a phone.

| Arden | Breccan |
| --- | --- |
| <img src="qr/2026-12-25-arden-playlist.svg" width="260" alt="QR code for Arden's mixtape"> | <img src="qr/2026-12-25-breccan-playlist.svg" width="260" alt="QR code for Breccan's mixtape"> |

The files are in the `qr` folder. If they're ever lost, any QR code maker can make new
ones from the addresses above. Choose error correction "H" (high).

## Add another time capsule

Copy a songs file and name it `YYYY-MM-DD-name-kind.yaml`, using the date the gift is
given, in lowercase with hyphens (`2030-06-01-arden-letters.yaml`). Change the contents,
then rebuild and publish. Once a name is on a chip or in print, never rename or reuse it.

## Backups

After each change goes live, GitHub automatically saves a zip of this folder under
[Releases](https://github.com/jeffdeville/jeffdeville.github.io/releases) and asks the
Internet Archive (web.archive.org) to keep a copy of each page. Look there if everything
else is gone. Keeping a copy of the folder on a family computer is a good idea too.
