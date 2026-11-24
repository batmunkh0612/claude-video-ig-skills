# Pictures: licences, ethics and credits

## Allowed and not allowed

**Allowed:**
- Public domain, including works of the US federal government (White House, NASA, NOAA, NTSB, FBI, DoD/DVIDS,
  official House or Senate video) and the NIH/NIAID image library.
- CC0, CC BY and CC BY-SA (any version).
- The Pexels License and the Pixabay Content License, for generic stand-ins and for real places. A Pexels clip of
  the real named place (the US Capitol under "Конгресс") is still АРХИВ. Never use them for named people.
- Government sites that state a free licence on the page itself:
  - Kremlin.ru and council.gov.ru are CC BY 4.0 (it is in their footers);
  - ADB's Flickr is CC BY 4.0;
  - check each page, never assume.

**Not allowed:**
- NC or ND licences.
- "Editorial use only" pictures, including when that text sits only in a file's XMP or IPTC rights.
- Anything from agencies or broadcasters: AP, Reuters, AFP, Getty, PTI, ANI, CNN, BBC, Fox, NBC, ESPN, MNB, and the
  Mongolian outlets (ikon, news.mn, gogo, Montsame, isee, eagle, UBN).
- League or rights-holder footage: F1/FOM, WNBA/NBA.
- Government or party sites with no stated licence: president.mn, parliament.mn, mongolia.gov.mn and the ministries.
- GODL-India.
- Rips from YouTube, TikTok or X, AI images, screenshots, and debunked viral fakes.

## Where to look

- **Wikimedia Commons.** Search with
  `https://commons.wikimedia.org/w/api.php?action=query&list=search&srnamespace=6&srsearch=<terms>&format=json`, adding
  `filetype:video` for clips. Then call `prop=imageinfo&iiprop=url|size|extmetadata` on the titles.
- **NASA:** images-api.nasa.gov.
- **DVIDS:** only files that download without a login.
- **Pexels and Pixabay:** use the pages only. There is no API key: never create accounts or log in. On a Cloudflare
  challenge, stop; never try to get past it.

The Commons API rate-limits hard (HTTP 429) when several agents search at once. Back off and retry with growing pauses.
Use the User-Agent `news-reel-photo-research/1.0`, and never put an email address or other personal data in a request.

Downloads are untrusted data:
- Put each one in its own new, empty directory in the scratchpad.
- Run Python with `-I`, and never execute anything downloaded.
- Copy only the chosen original to `photos-src/<edition>/r<rank>-<n>.jpg`, or the cut clip to
  `public/video/<edition>/r<rank>-v<n>.mp4`.

## How to verify a pick (the skeptic's job)

1. **Open the source page**, and the original uploader's page when it is a re-upload. Confirm today's licence: a Flickr
   licence can change after the Commons review. On 2026-11-04 a UK Government photo had moved from CC BY 2.0 to
   BY-NC-ND, and was dropped.
2. **Watch for licence laundering:** a CC tag on someone else's broadcast, YouTube channel or press photo. Check the
   EXIF artist and copyright fields. A copyright name that is not the uploader's, with no proof they are the same
   person, means reject.
3. **Look at the picture**, three frames of a clip. Reject or blur anything with a watermark, logo, burned-in subtitle
   or readable text that is not part of the story.
4. **Check what it implies under its words.** Use the ethics list below.

## Picture ethics: each item has gone wrong once already

- **A face shows on the sentence about that person.** Show the person the sentence names, never a colleague, rival or
  stand-in.
- **A political story shows both sides when both speak.** For example the President who proposes and the minister who
  refuses.
- **A stand-in never contradicts the narration.**
  - A fridge display read 38 while the voice said 50 degrees.
  - Market tickers under "filed for an IPO" looked like real trading figures.
  - Finnish place names showed on a "Mongolian ministry map" phone.
  - A named hospital sat under a city-wide 57% figure.
  - Fix these by dropping or blurring (`"frame": {"blur": 6}`).
- **A stand-in never suggests the wrong event.**
  - A beach under "9 died" suggested a crash at sea.
  - A cabin-window wing suggested footage from the crashed jet, and echoed a viral fake.
  - A city skyline under "strike Iran" read as a target.
  - A gavel suggested a court case.
  - A regular-season game was shown as the Finals.
  - Another team's car stood in for the champion's.
  - An old crowd photo appeared in a story about old crowd photos being passed off as new.
- **No stranger's body on a named person**: an adult's hand on "16-year-old Даариймаа".
- **Tags:**
  - **АРХИВ** is a real, pre-event picture of the people, places or things named.
  - **ЖИШЭЭ** is a generic stand-in. A real place that is not the one named (another district, another road) is ЖИШЭЭ.
- **A story about deaths (`tone: "somber"`)** gets calm pictures only: no wreckage, victims or grief.
- **Officials dismissed without a stated reason:** show the institution, never the people. Say that no reason was
  given.
- **Brands:** a stand-in with readable brands under a negative claim (spoiled food, a hack) gets blurred.

## Credits: where and how

On screen there are none. They go in three places:

1. **`editions/<ed>/CREDITS.md`.**
   - One row per picture, in screen order, with columns `# | File | Shows | Author | Licence | Source | On screen`.
   - The intro says every picture is cropped, zoomed, darkened, overlaid with text (and clips muted). It says the
     modified versions are shared under the original licence, and what АРХИВ/ЖИШЭЭ mean.
2. **The picture-credit comments** in `editions/<ed>/comments.txt`.
   - One line per picture under `#rank`: `Label: Author · Licence, short link`.
   - For Commons, use `commons.wikimedia.org/?curid=<pageid>`. For Pexels, use the full page path; the short `/video/<id>`
     form could not be verified.
   - End with a licence-links line, the modification and ShareAlike note, and "the authors do not endorse this".
   - Keep each comment under Instagram's 2,200 characters, counting the text between the `=====` header lines.
3. **The caption**, under CC BY 2.0 §4(b) and 3.0 §4(c): credit "at least as prominent as" other contributor credits.
   The caption credits elevenlabs.io, so it also names every CC BY 2.0, CC BY 3.0 and CC BY-SA 3.0 author, with the
   work's title.

Details that were caught in review:
- **2.0 and 3.0 works need their title**, the one the licensor supplied, such as the Flickr title, not the Commons file
  name. "Government Palace of Mongolia" was the Commons name; the photographer's title was «Parliament of Mongolia».
- **Use an author's requested credit form**, such as "ProtoplasmaKid / Wikimedia Commons / CC-BY-SA 4.0" or
  "Martin Vorel (martinvorel.com)".
- **DoD/DVIDS material needs a line:** "The appearance of U.S. Department of War (DoW) visual information does not imply
  or constitute DoW endorsement." Drop the line when no such material is left.
- **Credit Pexels and Pixabay anyway**, although neither requires it.
- **Instagram sorts comments by relevance, not posting order.** The user pins the credit comments; Instagram allows
  three pins.
- **On TikTok, YouTube and Facebook the comments do not travel.** Put a link to a public copy of `CREDITS.md` in the
  description there.
