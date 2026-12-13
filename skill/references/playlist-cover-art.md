# Playlist cover art

No Spotify API accepts a playlist image, and no connector tool exposes one. The working route is the
**web player's Edit details dialog, driven over CDP** — file input injected, then proof read back from
the playlist metadata. Verified end to end; the old "render a PNG and hand it to him to drag in"
hand-off is the fallback, not the expectation.

## Putting it live (the verified path)

1. `browser_exec` on the **local** profile (his Chrome, already signed in), `goto_url`
   `https://open.spotify.com/playlist/<id>`, wait, ~4 s settle.
2. `cdp('Page.setInterceptFileChooserDialog', enabled=True)` **before** clicking anything. Without it
   the click opens the OS file dialog and there is nothing left to drive.
3. Click the control matching `/choose photo/i` across `aria-label` + `innerText`. On a playlist with no
   artwork yet it sits directly on the empty-cover placeholder, and clicking it mounts the Edit details
   dialog (Name, Description, Edit photo, Save); on a covered one it lives under *More options → Edit
   details*. Search the whole document rather than assuming the menu path.
4. Inject the file: `DOM.getDocument` → `DOM.querySelector` for `input[type=file]` (it only exists
   after the click) → `DOM.setFileInputFiles` with the absolute path.
5. Read the acceptance signal correctly: the dialog gains an `img` whose `src` is a `data:image/…`
   preview (`jpeg` for a JPEG, `png` for a PNG — do not fail the step for not being `jpeg`), while
   `input.files.length` drops back to 0 once the file is consumed. **The file count is not the signal —
   the preview is.**
6. Click `Save` inside that dialog. It rewrites name and description too; harmless when they are
   unchanged, but re-read them if a rename was pending.
7. **Verify from metadata, never from the page.** `SPOTIFY_GET_PLAYLIST` returns `images[0].url`, and
   the identity to diff is its hash: a covered playlist answers one `image-cdn…/image/ab67706c…`
   entry, an uncovered one answers a `mosaic.scdn.co` 4-up of album arts (see the diagnosis note
   below — *not* an empty array). Download the served URL and look at the file to confirm *which*
   sleeve landed. The CDN serves a fixed
   small size (~300 px), which is plenty to confirm identity.

**The verification trap:** `document.querySelector('img[src*="image-cdn"]')` returns whatever card
happens to be on screen — the first match on a playlist page was another lane's cover, which reads as
a successful upload of the wrong artwork. Only the playlist object's `images` array is authoritative.

**Diagnosing "the cover isn't applied" before touching the browser.** `SPOTIFY_GET_PLAYLIST` (or
`GET_CURRENT_USER_S_PLAYLISTS`) answers `images[]` for a playlist with no custom artwork as a
**`mosaic.scdn.co` 4-up of the first four album arts** — not an empty array. So "mosaic present" is
the missing-cover signal and "one `image-cdn…/image/ab67706c…` entry" is the live one; an empty
array only happens on a playlist with fewer than the tiles needed to mosaic. Klangkörper
(`6RBOaZqYmIJERcVqT2G119`) is a standalone playlist — it is **not** in `tools/lanes.json`, so no job
ever uploads to it and its sleeve only moves by a manual round like this one.

## Size and the thumbnail gate

- Render at 1400×1400 (or 3000); Spotify re-encodes and serves small regardless. 1400 keeps the file
  a few hundred KB and loses nothing visible.
- **Check the artwork at 150 px before uploading.** That is the size it lives at in the library grid
  and the sidebar. A 2 px hairline at 1400 is 0.2 px there and disappears; a 34 px wordmark is
  unreadable. Thicken lines to ~5 px and take the wordmark to ~56 px, then look at the downscaled
  version itself rather than trusting the full-size render.
- A cover that only reads full-size is a failed cover, and the failure is invisible until it is live.

## THE VIVID SET — rejected the same day, kept as history (Soheil, 2026-11-23)

Verbatim: *"update all the playlists cover arts, use vibrant popped colors for distinction"*. This went live for under an hour and was rejected — *"minimal, delicated, quiet luxury and spot
less"*. The LIVE set is THE QUIET SET below; this section is kept because it records what a request
for distinction does **not** mean. The frame did not change — same typeface, same wordmark position, hairline rule
above it, one motif per lane, seeded grain — only the palette went loud, because seven near-black
tiles read as one tile with different grain in the library grid.

Generator: `~/Music/spotify/tools/make_covers_vivid.py` (renders all seven at 1400², their 150 px
thumbs, and `contact-sheet.jpg`). Writes to `~/Music/spotify/art/vivid/`.

| Lane | Field (top → base) | Motif | Axis |
|---|---|---|---|
| Deep | electric cyan `#00D6FF` → `#04284A` | white wave lines | horizontal, upper half |
| Gilt | amber `#FFD000` → `#FF7A00` | near-black vertical slabs | vertical |
| Broken | violet `#3E0C6E` → `#080214` | acid-lime `#C6FF00` skyline | jagged vertical |
| Trip | coral `#FF3D2E` → `#5C040E` | three cream slack strings, one lit point | horizontal |
| Classical | cobalt `#1B3BFF` → `#020628` | twelve descending hairlines | horizontal, descending |
| Haze | emerald `#00F0A0` → `#00705A` | crisp white bands (no halo) | horizontal |
| Drift | lilac `#D6BCFF` → `#7848C8` | dark cloud ellipses | the one light tile |

What survived the loud palette, and why:

- **A hue is not a distinction on its own — every lane still owns an axis.** Cyan waves and emerald
  bands are both horizontals but sit far apart on the wheel; nothing shares an axis *and* a
  neighbour's hue. Judge the contact sheet, never the single tile.
- **The wordmark is white on all seven** (one family) and **auto-fitted to the margin**: at the old
  fixed size `BROKEN` and `CLASSICAL` ran past the right edge, which is the same defect as a misprint.
  Measure with `ImageDraw.textlength` per glyph plus the tracking, shrink in 6 px steps, stop at 60.
- **Vibrant field, dark base.** The gradient still bottoms out at ~20% brightness so a white wordmark
  holds; a fully flat high-chroma field puts white type on its own hue and the name disappears.
- **Three tiles were rejected on the contact sheet and re-cut**: cream-on-amber (Gilt) and white-on-
  mint (Haze) were muddy, and dark type on lilac (Drift) was the least readable tile. Fixes: slab ink
  to near-black plum, Haze's bands to crisp full-alpha with no glow, white wordmark everywhere.
- **Sparse motifs need weight.** Deep's waves at 4 px and Trip's strings at 5 px vanished at 150 px;
  width 6 and a 22 px lit point survive. It is the inverse of the faint-element rule above: a *bold*
  motif needs no halo, a *thin* one needs alpha and width both.

Two things this upload round taught about the route (both cost time):

- **Scope the Save click to the dialog that holds the preview**, never `[role="dialog"]` `.pop()`.
  The web player can have a country/location picker open behind the edit dialog; the popped dialog
  was the picker, so the click landed in the wrong form while the cover saved anyway — lucky, and
  not reproducible. Use `.find(d => d.querySelector('img[src^="data:image"]'))` and click Save inside it.
- **Verification costs zero API calls.** Reload the playlist and diff the cover URL: the header image
  is `image-cdn*.spotifycdn.com/image/ab67706c…`, and a successful upload changes its hash. Fetch that
  URL with `curl` and look at it at 300 px (the served size) — no `SPOTIFY_GET_PLAYLIST` needed, which
  matters on a day already spent against the 30-call cap.

## THE QUIET SET — live from 2026-11-23 (this is what the sleeves are)

After the vivid round below came back as *"the texts suck ... minimal, delicated, quiet luxury and
spot less, these look like the came outta microsoft paint"*, the live set is `make_covers_quiet.py` →
`~/Music/spotify/art/quiet/`. Six ink fields at a 3–7% hue tint and one pale tile (Drift), a single
hairline mark per lane, and a small light-sans wordmark — no accent colour, no rule, no glow.

What actually made the difference, in order of how much it mattered:

- **The type was the whole complaint, and it was a font bug.** `Inter.ttf` is a variable font at
  `~/.fonts/itoll/Inter.ttf`; `ImageFont.truetype()` gives you the *default* instance, so the quiet set
  was silently rendering as bold DejaVu Serif — a 232 px bold serif wordmark is the "Microsoft Paint"
  read, and no amount of spacing fixes it. Reach the weight explicitly:
  `f.set_variation_by_name('Light')` after loading (names: Thin / ExtraLight / Light / Regular / …).
- **Size down, track up.** Wordmark `S * 0.050` (70 px on 1400) with 0.30 em tracking. At 8–9% of the
  tile it is a title; at 5% it is an imprint mark and the sleeve stops shouting.
- **No rule above the wordmark.** A hairline rule looked like a leftover dash in three separate reads,
  including when it measured to within 1 px of the word's ink (the vision check was wrong, but an
  element that needs a ruler to defend an accusation is a weak element). Remove it: air does the work.
- **One invisible box for every mark.** All seven figures are drawn inside a box of 40% × 52% of the
  motif block at the same stroke and alpha; only the figure inside changes. Without that, the set reads
  as seven unrelated icons ("student exercise") however consistent the palette is.
- **The hue belongs in the ink, not in a field.** `(17,27,32)` → `(7,12,15)` for Deep is a *teal-black*;
  a saturated cyan field was the thing he rejected. Distinction at thumbnail scale survives on
  3–7% tint plus a distinct figure, which is exactly how real label series work.
- **Seeded grain is for banding, not texture:** 70k pixels at ±2. Anything visible reads as noise at
  150 px and as dirt on a print.
- Drift stays the one light tile. He has never objected to it and it breaks a box of seven near-blacks.

### The vivid round, kept as history (superseded the same day)

Verbatim: *"update all the playlists cover arts, use vibrant popped colors for distinction"*. Built as
`make_covers_vivid.py`: seven saturated fields (cyan / amber / violet / coral / cobalt / emerald /
lilac), one bold motif each, white wordmarks. It was live for under an hour and rejected — **a request
for distinction is not a request for saturation**; what he wanted was seven sleeves you can tell apart
*without* the set becoming loud. Distinction came from hue-in-ink and figure, not from chroma.

Two things the upload round taught (both cost a retry):

- **Scope the Save click to the dialog holding the preview**, never `[role="dialog"]` `.pop()` — the
  web player can have a country/location picker open behind the edit dialog and the click lands there.
- **An upload can report success and not take.** 3 of 7 quiet uploads and 2 of 7 vivid ones silently did
  nothing: the preview appeared, Save closed the dialog, the cover did not change. Only one verification
  is real — reload the playlist and diff the header image URL (`image-cdn*.spotifycdn.com/image/ab67706c…`);
  if the hash is unchanged, upload that lane again. Never accept "saved" as evidence, and never navigate
  away inside the same second as the Save click (give it ~2 s, then reload).
- **Verification costs zero API calls** — `curl` the served URL and look at it at 300 px, its real size.

## Design register

- **Draw it in code — no stock photography, no composer busts, no parchment.** The register that fits
  him is the record-label sleeve (ECM-like): near-black or ink field, one warm accent (champagne
  `#c9b596`), a tracked serif wordmark, and nothing decorative. Quiet luxury is restraint and space,
  not ornament; a literal image is the fastest way to make it look cheap.
- **Seeded grain, not noise per render.** A `random.Random(<fixed seed>)` walk of ~260k pixels at
  ±5 amplitude over the gradient gives a film texture and makes the render reproducible.
- **The motif should mean something in the lane's own terms.** Classical's sleeve is twelve
  descending hairlines — one per work, drawn as a diminuendo, wordmark below — so the cover states the
  same arc as the tracklist. A motif that could belong to any playlist is decoration.
- **Generators live in `~/Music/spotify/tools/cover_art.py`**; edit the constants there, never
  hand-paint a PNG. *(Live set since 2026-11-23: `make_covers_vivid.py` — see THE VIVID SET.)*
- **A re-identified lane gets a NEW generator file, never an edit of the old one.** The old script is
  the only record of the retired identity's sleeve; leave it in place and write the successor beside it
  (`make_cover_trip_colombia.py` next to `make_cover_trip.py`). Same family frame, new hue, new motif.
- **A stack of hairlines must end flush.** Independently jittered start and end points read as a
  misprint rather than handwork, and the misprint is what makes a sleeve look cheap at thumbnail size;
  vary brightness and spacing along one smooth axis and align both ends to the motif's block edges.
- **The 150 px check fails on the faintest element first.** Secondary motif elements that read as
  elegant restraint at 1400 px read as compression noise at library size; raise their **alpha** before
  their width, because the line has to stay fine to stay in register.

## The family system (one set, one hue per lane)

Shared: same typeface, same wordmark position (bottom-left, inside a 56 px margin), a hairline rule
above the wordmark, one flat background gradient, one geometric motif per lane. Only hue and motif
change — that is what makes the covers read as one set rather than six unrelated tiles.

| Lane | Field | Ink | Motif |
|---|---|---|---|
| Haze | grey-green, light at the base | warm bone | soft horizontal fog bands |
| Deep | dark teal | pale aqua | thin wave lines held in the top half |
| Broken | violet-grey | lavender white | jagged skyline bars |
| Drift | pale cream (the one light tile) | near-black | blurred cloud blobs |
| Trip | oxblood → near-black (warm, the only dark lane that carries heat) | champagne bone | three slack strings sagging across the field, one plucked point as the only light source (`tools/make_cover_trip_colombia.py`) |
| Classical | ink, near-black | champagne | twelve descending hairlines + tracked serif wordmark |

Retired lanes (Room, Sun, Peak, Signal, Forge) keep their historical covers as artefacts; do not draw
new ones for a lane that no longer exists.

Rules that keep the dark lanes separable — at thumbnail size only the dominant axis survives:

- **Each dark lane owns a different axis.** Vertical slabs, jagged skyline, horizontal strata. A
  second grey-bars-on-black cover fails as a *set member* even when it is a fine image alone — judge
  the contact sheet, not the single tile.
- **Exactly one lane carries a saturated accent.** A second accent lane spends the distinction the
  first one earns. The accent must be a real light source (bright core, graded halo, tapered ends),
  never a flat full-width stripe — that reads as a UI scanline.
- **All artwork stops above the rule** (~200 px from the bottom on a 640 tile). Anything crossing it
  kills the first letters of the wordmark; shorten the motif rather than moving the rule.

## PIL recipes (no numpy needed)

- **Vertical gradient**: build a `1 × H` image, set one pixel per row by interpolating top→bottom,
  then `resize((S, S), Image.BILINEAR)`.
- **Grain**: seeded pixel walk (above), or `Image.effect_noise((S, S), sigma).convert('L')` merged to
  RGB and blended at ~0.06.
- **Glow / halo**: draw the element at full alpha into an `RGBA` overlay, `GaussianBlur` it, composite
  the blur **then** the crisp line on top. A line drawn only as a blur has no core and looks foggy.
- **Vignette**: draw a large soft ellipse mask, blur it heavily (~180 px), composite the gradient
  against a near-black plate through that mask.
- **Variable fonts**: `ImageFont.truetype(path, size)` then `set_variation_by_axes([700])`. Google
  Fonts ships them at `github.com/google/fonts/raw/main/ofl/<family>/<Family>%5Bwght%5D.ttf`; the
  URL-encoded brackets must be renamed on disk or FreeType cannot open them. DejaVu/Liberation are
  the fallback and read noticeably more dated.
- **Tracking**: PIL has no letter-spacing — draw character by character, advancing by
  `draw.textlength(ch) + tracking`.

## Sleeve-note descriptions

Descriptions are listener-facing copy, not documentation: no BPM, no keys, no "verified", no track
counts, no note about how the set was built or what changed. One or two sensory sentences describing
the feeling of the room. Example register: *"Concrete and pressure. Nothing to hum, everything to
feel — sound built to move a room rather than decorate it."*
