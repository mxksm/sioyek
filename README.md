# Custom Sioyek Configuration

macOS configuration, keyboard shortcuts, themes, and a build launcher for the
[mxksm/sioyek-app](https://github.com/mxksm/sioyek-app) fork of
[Sioyek](https://github.com/ahrm/sioyek). The fork adds PDF tabs, split view,
drawing tools, a temporary laser pointer, and searchable floating document pickers.
See the [app README](https://github.com/mxksm/sioyek-app#readme) for the fork's
features and instructions for building directly from source.

## Configuration

- [keys_user.config](keys_user.config): keyboard shortcuts.
- [prefs_user.config](prefs_user.config): colors, startup commands, pen settings,
  laser duration, and search preferences.
- [commands/](commands/): Typst reverse-search bridge and Tinymist installer.
- [sioyek-app-revision](sioyek-app-revision): the app commit used by the build launcher.

The app bundles the default `keys.config` and `prefs.config`. Put custom bindings
in `keys_user.config` and preferences in `prefs_user.config` or `prefs_local.config`;
copies of the default files in this directory are not loaded by the Mac app.

Keep machine-specific settings in **`prefs_local.config`**, beside
`prefs_user.config`. It is loaded last and ignored by Git, so pulls do not replace
it or conflict with changes to the public defaults. The build launcher creates
an empty file when needed; it never overwrites an existing one.

For example, create/edit `~/.config/sioyek/prefs_local.config` with:

```conf
pdf_library_path ~/Documents/university
```

Leave `pdf_library_path ~/Documents` in the tracked `prefs_user.config`. Other
preferences can go in the local file too. Restart Sioyek after editing the local
file; no rebuild is needed. For an existing installation, create the local file
before opening Sioyek with this configuration.

## Themes and file navigation

- **Theme picker** — `Space th` opens a floating, searchable list of 26 palettes.
  Start in normal mode: `j`/`k`, `gg`/`G` navigate; `i` or `/` starts searching;
  Enter applies a theme. Escape returns to normal mode, then closes the picker.
- **Favorite themes** — Option+1–5, Option+8–9, and Option+0 keep their original
  themes. The picker shows assigned shortcuts and the current theme.
  Slots 6 and 7 are available for personal favorites.
- **File Navigation** — Open the previous PDF with Shift+D or the next with Shift+L, sorted alphanumerically within the current directory. Navigation wraps at the ends and stays in the focused split pane, even when the destination PDF is already open in the other pane. Shift+L/D reuse the current tab for new files. Cmd+Shift+L/D keep it open and add a tab. Both shortcuts reuse existing tabs.
- **Current Folder** — Browse the current PDF's directory with Space F D.

> Keep this configuration at `$CONFIG_DIR/sioyek`, or `~/.config/sioyek` when `$CONFIG_DIR` is unset.

In **Space T H**, move with `j`/`k` or the arrow keys to preview themes across
the app. **Enter** saves the selected theme; **Esc** closes the picker and restores
the original theme. When editing the search, the first Esc returns to normal mode.
Previews do not change the saved selection.

Themes live in `themes/<name>.config`, with one palette per file. `source_theme
catppuccin_latte` in `prefs_user.config` supplies the fresh-install default. The
chosen theme is saved as `theme <name>` in **`prefs_local.config`**, which Git ignores.
Existing `theme_state` selections migrate automatically on startup, then the old
file is removed. An explicit `theme` setting in local preferences takes priority.
Switching themes never rewrites `prefs_user.config`; pulling updates therefore
preserves the local selection. `prefs_local.config` loads after the palette,
so personal color overrides and favorite assignments take precedence.

For example, in `prefs_local.config`:

```conf
theme nord
theme_slot_1 nord
theme_slot_6 rose_pine
theme_slot_7 paper_sepia
```

These assign Option+1, Option+6, and Option+7. Use the palette filename without `.config` as the identifier. Friendly display
names come from metadata in each palette file. Any slot
0–9 can be reassigned. The key bindings themselves remain in `keys_user.config`.
You can also run `set_theme(nord)` in a macro.

The original favorites now have these display names:

| Shortcut | Display name | Palette identifier |
| --- | --- | --- |
| Option+1 | Flexoki Dark | `flexoki_dark` |
| Option+2 | Monokai Midnight | `monokai_midnight` |
| Option+3 | Slate | `slate` |
| Option+4 | Tokyo Dracula | `tokyo_dracula` |
| Option+5 | Cocoa | `cocoa` |
| Option+8 | Gruvbox Light | `gruvbox_light` |
| Option+9 | Catppuccin Latte | `catppuccin_latte` |
| Option+0 | Paper White | `paper_white` |

Other renamed palettes are Sandstone (`sandstone`), Parchment (`parchment`),
Catppuccin Graphite (`catppuccin_graphite`), and Violet Charcoal (`violet_charcoal`).

To make a personal palette, copy an existing file to `themes/local-my-theme.config`
and edit its colors. Files named `local-*.config` are ignored by Git and appear
in the picker automatically the next time it opens. Keep the palette's complete
set of color settings so switching from another theme gives consistent results.
Set `# name: My Theme` and `# description: Dark · muted colors` at the top of a
palette to choose its picker label and description. Themes are sorted by their
display names. Editing the active palette reloads it immediately.

## Installation

Requires macOS 14+, Homebrew, Python 3, and Xcode command-line tools.
If a Sioyek configuration already exists at the destination, back it up before
installing this configuration.

```sh
mkdir -p "${CONFIG_DIR:-$HOME/.config}"
git clone https://github.com/mxksm/sioyek.git "${CONFIG_DIR:-$HOME/.config}/sioyek"
cd "${CONFIG_DIR:-$HOME/.config}/sioyek"
bash build-sioyek.sh
```

The launcher downloads and builds the exact source commit listed in
`sioyek-app-revision`. A separate source checkout or GitHub token is not required.
The launcher caches source, object files, and Qt under
`~/Library/Caches/sioyek-build`. Local builds skip release archives and reuse the
signed Qt runtime when the SDK and linked libraries match. The first build
after an SDK change takes longer. The build preserves your user configuration.

Quit Sioyek and reopen the installed app afterward. The build prints its path:
`/Applications/sioyek.app`, or `~/Applications/sioyek.app` if `/Applications`
is not writable. It keeps a backup of the previously installed app. Open the
printed path explicitly if both locations contain an installation.

Press `t` for the wide floating table of contents. Use `j`/`k` or `gg`/`G`
to select sections, `i` to search, and Enter to jump. Esc returns to normal mode
or closes the panel; left/right arrows collapse/expand chapters in normal mode.

Press `gp`, type a page number, then Enter to jump to that page (for example, `gp12` then Enter).

## Floating menus and compact status

Bookmarks, highlights, marks, portals, the older document/window lists, and
configuration-file and custom-option menus use the same wide floating picker.
They start in normal mode: `j`/`k`, `gg`/`G`, `i` to search, and Enter to select.
Existing delete/edit actions remain available; Cmd+Delete removes the selected
entry even while the search field contains a query.

`sb` controls the compact **status badge** in each PDF pane (bottom-right by default).
In split view, `sb` changes both panes together. In automatic mode, each pane reveals and fades its badge independently.
In `:`, choose **Choose status badge corner** (`select_status_badge_position`),
then pick a corner and press Enter. The choice is saved in `prefs_local.config`
and survives restarts; Escape cancels without changing it.
It normally shows only the page count. Active tools add a short label; the pen
also shows its width and ink color. Search shows the current match, and zoom
appears for 1.5 seconds after changing it. No full-width strip is reserved.

After escaping a PDF search, `n` or `Shift+n` restores the last query and jumps
to the next or previous match from the current reading position.

**Space f p** labels visible PDF links just like `f`, but opens the chosen
reference in a floating PDF preview. Type its number; with ten or more visible
links, confirm with Enter. **Esc** closes the preview without moving the main
view. While the preview is open, normal movement, page jumps (`d`/`l`, `gg`/`G`,
`gp`), zoom (`K`/`J`) and fitting (`zz`, `=`) control the preview. The PDF behind
it and the other split pane stay in place. External web links still use `f`.

**Space /** searches only the current text selection. Without a selection, drag
a rectangle around the area to search, then type the query. `n` / `Shift+n` stay
within that area, including when restoring the query after Esc. Plain **/**
always starts a whole-document search.

**`]s`** and **`[s`** jump to the next and previous section in the PDF outline,
including subsections. Each jump fits and centers the destination page like
`zz`. Headings on the same page still count separately, with the current
heading shown in the status message. **`]a`** and **`[a`** visit highlights, notes and bookmarks
in reading order. A count skips ahead or back by that many locations. For example,
`3]s` moves forward three sections. The definition portal now uses `]d`.

Floating windows, tabs, hints, and badges have shadows off by default.
Use `:toggle_shadows` to switch them on or off for the session. To start
with shadows enabled, add `show_shadows 1` to `prefs_local.config`.

The tabs use the same theme colors in a centered floating strip, with square
edges and space around it. It fits the tab labels and scrolls horizontally when
needed; `st` cycles its visibility mode.

Errors (including missing contents or SyncTeX data) appear inside the Sioyek
window. Dismiss them with **Enter**, **Esc**, or the Dismiss button.

Workspace-save confirmations, ink copy/cut/paste feedback, and text-selection
notices disappear after three seconds. Active input prompts remain until completed
or cancelled.

Pending key sequences show **Awaiting key** and a compact list of continuations.
For example, **Space** lists the file shortcuts; **Space f** narrows them to
**f**, **l**, **w**, and **d**. Complete the shortcut or press **Esc** to cancel.
To hide the continuation panel, set `show_command_hints 0` in `prefs_local.config`;
the pending-key status remains available.

`sb` (status badge) and `st` (tab bar) cycle **visible → hidden → automatic → visible**.
The supplied configuration starts in automatic mode. Page changes reveal the badge;
tab, workspace, and split-focus changes reveal both overlays. Zoom, tool changes,
and confirmations also reveal the badge. Search counts, pending keys, rectangle/point
selection, linking, and network activity keep it visible until finished or cancelled.
The overlays fade without moving or recoloring the PDF. Hovering the visible tabs
keeps them available for clicking. An explicit hidden mode stays hidden.

Optional settings in `prefs_local.config`:

```conf
# 0 = hidden, 1 = always visible, 2 = automatic
status_badge_visibility 2
# Corner: bottom_right, bottom_left, top_right, or top_left.
status_badge_position bottom_right
tab_bar_visibility 2
navigation_sidebar_visibility 2
# Milliseconds; set fade duration to 0 for instant transitions.
navigation_ui_duration 900
navigation_ui_fade_duration 140
# Include the current chapter in the compact status panel.
status_bar_show_chapter 1
# Restore the legacy strip and status_bar_format customization if preferred.
# compact_status_bar 0
```

## Annotation shortcuts

- `c`: toggle the pen; the filled cursor shows its color.
- In pen mode, hold Cmd for 250 ms to show the wheel. Move one finger around the trackpad to preview red, orange, yellow, green, cyan, blue, violet, or magenta. Release Cmd to select. Move back to the center or press Esc to cancel.
- Cmd+R / Cmd+G / Cmd+B: select red / green / blue ink. Option+C changes pen width.
- Set `default_freehand_thickness 2.5` in `prefs_local.config` to override the shared pen width of 4. Values range from 0.1 to 100.
- Hold the right mouse button while drawing to erase; release to return to the pen.
- Shift+C: toggle circular eraser (removes only touched portions of strokes); Escape exits.
- Shift+P: rectangle eraser.
- Option+V: lasso ink. Draw around strokes, drag inside the selection to move, or
  drag a corner to scale. Escape cancels an active drag or exits the lasso.
  With strokes selected, use Cmd+R/G/B or hold Cmd for the color wheel to recolor
  the group in one undoable edit. The pen keeps its previous color.
  In lasso mode, `y` copies and `d` cuts. Even after leaving the lasso,
  `p` pastes the last copied or cut drawing at the center of the pane;
  the pasted group stays selected for moving/scaling. Press `c` to return to the pen.
  Named registers work with `"ay`, `"ad`, and `"ap` (letters a–z), shared across
  PDFs and windows until the app quits. The ink clipboard uses at most 32 MiB.
  Moves, scaling, cuts and pastes support Cmd+Z / Cmd+Shift+Z and save automatically.
  The lasso edits ink on unrotated PDFs, including the blank canvas.
- Shift+V: toggle a glowing red laser trail. Hold the left mouse button to draw;
  release to fade from the beginning. Escape clears it.
  Laser marks are temporary and never saved.
- `u` / Cmd+Z / Ctrl+Z: undo drawing or erasing; Cmd+Shift+Z: redo. Each brush eraser drag (including right-click erasing) is one step; rectangle erasing and clearing drawings are undoable too.
- Shift+A: create a text box; `w`, then `a`: delete a visible annotation.

Set the laser's lifetime after release in `prefs_user.config`:

```conf
laser_pointer_duration_ms 1450
```

Values are milliseconds, from 100 to 60000. Smaller values fade faster;
larger values fade slower. Changes apply to the next released stroke.

## Shortcuts and commands

Press `:` for a wide floating list of commands and their keyboard shortcuts.
It starts in normal mode: `j`/`k` move through results, `gg`/`G` jump to the ends,
and `i` enters the search field. Search filters the list as you type. Enter runs
the selected command; `yy` copies its name. Escape returns to normal mode, then
closes the picker. The selected command's description appears below the list.
`?` is intentionally unbound.

Inside `:`, **Tab** switches between **Search commands** and **Search shortcuts**. Press actual keys: **Space**
shows bindings containing Space, and adding `f` narrows them to matching file
shortcuts. Pressing **Cmd**, **Ctrl**, **Alt**, or **Shift** alone immediately
filters matching shortcuts; adding modifiers narrows the filter. It stays visible
after release, so you can browse without holding the keys. Use **↑/↓** to select,
**Enter** to run, and **Backspace** to clear that modifier filter or remove the
last recorded key. Pressing a non-modifier key records the actual chord.
**Tab** or **Esc** returns to name search; both search queries are remembered
while the picker stays open.

## Finding documents

To browse outside the library, use **Space fd**, press **i**, and type a folder
path such as `~/Downloads/`. You can also paste a complete PDF path and press
Enter. Paths can be absolute, home-relative (`~/`), or relative to the folder
currently shown. These folders do not need to be added to the library.

- Space F L: search library PDF filenames and titles, including files never opened before.
- Space F W: search text across every page of library PDFs.
- Both library pickers start in **Fuzzy matching**. Tab switches to **Exact matching**
  and back, keeping your query, Vim mode, and search scope. Fuzzy matching accepts
  words in any order. PDF contents search ranks phrases (including hyphenated
  forms) first, then scattered terms, then matches with one typo in a word of
  four or more characters. The preview opens on the best matching page.
  Exact matching preserves the phrase and its surrounding spaces. Press i to type.
- Space F F: search recent documents.
- Space F D: browse and search the current PDF's directory.
- Press each key in sequence. These replace the old Shift+O, Cmd+Shift+O,
  Ctrl+Shift+O, Cmd+Shift+F, and Space F A aliases. Apostrophe is “go to mark.”
- Each document picker has a PDF preview on the right. Ctrl+L / Ctrl+D browse
  preview pages (Ctrl+U also goes back). Content search lists each file once,
  highlights its matches, and lets you use [ / ] in normal mode to jump between
  matching pages. Enter opens the previewed page. Nearby results are preloaded
  and cached to avoid a loading flash while moving through the list.
- Filename search matches filename, PDF metadata title, or text on the first page. Words can be
  entered in any order; capitalization and accents do not matter. Small typos are
  tolerated with `fuzzy_searching 1` in `prefs_user.config`.
- Use the arrow keys and Enter to choose a result.
  The selected file opens in the pane that launched the picker.
- Long lists expand to the available window height. Scroll to see further results;
  arrow keys stay within the picker at either end of the list.
- Cmd+Delete removes the selected entry from recents, including while searching.
  The search text stays intact, and the PDF remains on disk.
- In the folder picker, Enter opens a folder. Backspace in an empty search field,
  or Option+Up, goes to its parent. Pasting a file or folder path also works.

The public `prefs_user.config` defaults to:

```conf
pdf_library_path ~/Documents
```

Set a different location in the ignored `prefs_local.config` described above.
Use semicolons for multiple folders, for example:

```conf
pdf_library_path ~/Documents; ~/Downloads; ~/Books
```

Results combine every folder and its subfolders; overlapping files appear only
once. An unavailable folder does not block the others. Spaces need no quotes;
semicolons are separators. `~` means your home folder. Reopen the picker after
changing the setting. Library
results show their containing folders; folder names are searchable too. Scans run
in the background, use a session cache, and refresh on opening and every 30
seconds while the picker is visible. Hidden folders and symlinks are skipped.
Scanning leaves recents untouched; Enter opens the selected PDF.

Exact content search matches a case-insensitive phrase with normalized whitespace. Leading and trailing spaces are meaningful: ` he `
requires spaces around `he`, so it does not match inside `the`.
It extracts text in the background and caches it on disk, refreshing changed PDFs.
Results arrive progressively, one per PDF, up to 2,000 PDFs per query.
Unreadable or encrypted PDFs are skipped; scanned images require an OCR text layer.

Titles are indexed locally in the background and cached for the running session.
Image-only scans need searchable text or title metadata to match by title.

All document pickers start in **normal mode**. Press `i` to type a search, then Escape to
return to normal mode. Escape in normal mode closes the picker; Ctrl+C closes
immediately. The heading shows the mode.
In normal mode, `j` / `k` navigate results, `gg` / `G` select the first / last
result in the current search, and `i` / `a` resume typing. Use
`h` / `l`, `w` / `b` / `e`, and `0` / `$` to move through the query; `v` starts
visual selection and `x` deletes it. `~` swaps uppercase/lowercase in the
selection and returns to normal mode. In normal mode, `~` toggles the character
under the cursor (`3~` toggles three characters). `s` replaces the selection or
current character and enters insert mode (`3s` replaces three characters).
These work in all Vim-enabled
text fields, including prompts and annotations. `yy` copies the selected file or folder's full
path (using aliases and shell quoting) to the system clipboard; visual-mode `y` copies search text (`Vy` copies the
whole query). `p` pastes, and `u` / Ctrl+R undo / redo search edits. `dd`, `dw`, and
`cw` delete or change text. Escape leaves visual mode before closing the picker.
See the [full editing shortcuts](https://github.com/mxksm/sioyek-app#vim-style-search-editing)
for the supported motions and commands.

PDF text search (`/`) opens in insert mode so you can type immediately. Escape
returns to normal mode for Vim editing; Enter submits from either mode. Document
and command pickers keep their normal-mode default. All text-only prompts
(including text annotations, rename, and workspace names) start in insert mode.
To reopen a text annotation from the keyboard, press `sa`, then type its label.
The editor opens with the existing text ready to edit in a taller multiline box.
Enter adds a newline; `o` opens a line below in normal or visual mode. Cmd+Enter
saves. Drag anywhere on the panel outside its text fields to move the editor. Escape only returns to normal mode;
it never closes a note. Use `:wq` to save and close or `:q` to discard and close.
You can also use `;wq` and `;q` in normal mode. Outside text fields, `;`
opens the same command picker as `:`. Both remain literal punctuation in insert mode.
Discarding restores an existing note’s previous text or removes an unfinished new note.

Selected text notes can be moved on the PDF: click a note once to select it
(yellow), then left-drag it to its new position. Its text, size and formatting
are preserved, and the position is saved. Double-click still opens the editor.
**Cmd+Plus** (or **Cmd+=**) and **Cmd+Minus** scale a selected note by 10%,
changing its actual font size and box dimensions together around the top-left
corner. They also work while editing: `:wq` saves the new size and `:q` restores
the original. Scaling a selected note outside the editor saves immediately.

The active split pane's page badge uses the theme's selection color. If the
status badge is hidden, a small ACTIVE badge still identifies the focused pane.
### Saved locations

**Ctrl+S** (`save_navigation_state`) appends the current PDF, page position and
zoom to the list. Saving is entirely manual: page jumps, links, search, marks,
scrolling and tab changes neither add stops nor change saved positions. Saving
after visiting an older stop still appends at the end and keeps newer stops.

**Ctrl+O** visits saved locations in reverse chronological order; **Ctrl+I** goes
forward. If you have moved away from the selected stop, Ctrl+O restores that
stop first, then continues backwards. Unavailable PDFs are skipped.

A narrow numbered sidebar appears at the left edge after the first save. Click
another number to jump there, or hover to see its file, page and text excerpt.
It overlays the edge without changing PDF size or zoom.

- **Ctrl+A** (`toggle_recent_history`): return to the newest saved location after moving
  away. Press again without moving to go to the second-newest save; subsequent
  presses alternate between those two. Unavailable PDFs are skipped.
- **Space H H** (`toggle_navigation_sidebar`): cycle visible → hidden → automatic.
  Automatic mode reveals the rail when saving or visiting stops, then fades;
  hovering keeps it visible. `navigation_sidebar_visibility` sets the default
  (0 hidden, 1 visible, 2 automatic); `navigation_ui_duration` and
  `navigation_ui_fade_duration` control its timing.
- **Space H F** (`show_navigation_history`), or its **↗** button: expand into the
  shared floating Vim search with PDF previews. Browsing previews leaves the
  reading view unchanged; Enter jumps and Escape dismisses it. **Cmd+Backspace**
  deletes the selected stop, including in filtered results, without moving the PDF.

Each split pane has its own list. Set `navigation_history_size` in
`prefs_local.config` to choose its limit: **5 by default**, up to **15**;
**0 clears and disables saved history**. Reducing the limit keeps the newest
stops (oldest removed first). The limit also applies when restoring a session
or workspace.
Named workspaces save both lists, the selected stops, and
each sidebar's visibility. Text excerpts are captured when saving; page images
are loaded only when expanding. Restored stops remain fixed locations within
the configured limit; no further entries are added automatically.

When a PDF recompiles, each pane keeps its page, position within the page, and zoom.
To follow a passage when edits move the text, set `follow_text_on_reload 1` in
your preferences. If Sioyek cannot locate the passage, it keeps the page position.

PDF recompiles preserve drawings and their undo history at their page positions.

When a local LaTeX or Typst PDF reloads, thin margin bars mark edits for four
seconds. A deletion marks the line where the remaining text joins. Sioyek
compares text and embedded images across page breaks, ignoring line wrapping
and spacing. Formatting and vector-only changes may go unmarked. Set
`show_reload_changes 0` in `prefs_local.config` to disable the comparison.

Regular PDF search highlights all visible matches (`should_highlight_unselected_search 1`
in `prefs_user.config`), with a separate color for the active match. Library content
previews also highlight every occurrence on the previewed page. `n` / Shift+N
step through matches; when the active match scrolls offscreen, the visible match
nearest the center becomes active. On a page with no visible matches, stepping
resumes from your current position.

`render_cache_size_mb 256` limits retained page images across windows. Visible
images stay protected; this is not a cap on total Sioyek memory. It allows unused
large images from fullscreen/zooming to be released after a short grace period.

## Tabs and split view

- Cmd+T: open the persistent blank canvas; Cmd+W or `Space x`: close the current tab (the last tab returns to the canvas).
- Cmd+Shift+W closes the current tab and selects its left neighbor. Closing the first tab selects its right neighbor.
- Cmd+Shift+T: reopen the last closed tab with its reading position. Repeat to restore earlier closed tabs.
- Cmd+1–8: select a numbered tab in the focused pane. Cmd+9 selects the last tab.
- Shift+E / Shift+R: select the tab to the left / right, wrapping at either end.
- Option+R / Option+Shift+R: rotate clockwise / counterclockwise.
- Shift+, (`<`) / Shift+. (`>`): move the focused PDF's tab one place left / right.
  Tabs stop at either end without wrapping; both split panes keep their views.
- `a`: toggle the previous tab in the focused pane. Each split keeps its own
  visits, which follow its PDF when swapping sides. With no previous tab in
  that pane, the shortcut does nothing.
- Ctrl+Tab: cycle through tabs in most-recently-used order. Keep Ctrl held to
  display the switcher; release Ctrl to open the selection. Shift reverses direction.
  A quick tap switches without showing the panel; the PDF stays unchanged while
  choosing from the open switcher.
- Cmd+Backslash: toggle side-by-side PDF panes sharing the same tabs.
- Cmd+Shift+Backslash: toggle top-and-bottom panes. Switching between the two
  layouts preserves both PDFs and their reading positions. Repeating the current
  layout's shortcut collapses it; there are always at most two panes.
- Ctrl+K / Ctrl+J: focus the top / bottom pane.
- Cmd+L: link navigation in both panes (opens a split if needed). Both indicators
  light up. Movement, page jumps, zoom, fitting and rotation apply to both,
  including navigation macros. Tab selection, annotations and mouse-wheel
  scrolling stay independent. Closing the split disables linking.
- Ctrl+H / Ctrl+L: focus the left / right pane; Cmd+Option+W switches sides.
- Cmd+Ctrl+H or Cmd+Ctrl+L: swap the panes, keeping their vertical reading positions
  and fitting each PDF to its new pane width. Focus follows the same PDF. Works
  with either split orientation.
- Drag the divider to resize the panes; each PDF scales with its pane width,
  preserving its zoom relative to fit-width, horizontal pan, and reading position.
  Keyboard divider movement does the same. The active page badge marks the focused
  pane (or an ACTIVE badge when the status bar is hidden).
- Ctrl+Shift+H / Ctrl+Shift+L: move the divider left / right by 5% per press.
  For stacked panes use Ctrl+Shift+K / Ctrl+Shift+J to move it up / down.
  Ctrl+= centers the divider in either layout. Numeric counts work too.
  These commands are also searchable in `:` as "split divider".
- Ctrl+T: open a separate window; Ctrl+W: close the entire window.
- `st` / `sb`: cycle tab bar / status badge visibility.

Collapsing a split keeps the focused PDF and remembers the companion's reading
position and zoom while its tab remains open. Reopening also restores the divider
proportion, even after resizing the window; each orientation remembers its own
proportion. Startup restores the saved tabs and split layout.

## Named workspaces

- **Cmd+Shift+S** (`save_workspace`): name and save the current window's layout.
  Saving the same name updates it; the last name is prefilled.
- **Cmd+Shift+P** (`open_workspace`): search saved workspaces and press Enter to
  restore one in the current window. Other windows stay as they are.

The picker opens as a list by default. Set `show_workspace_previews 1` in
`prefs_local.config` to preview the saved pages in their split layout. The
line above a pane marks keyboard focus and the tick beside each page shows
its reading position.

Workspaces save tab order, the selected PDF in each pane, each tab's zoom and
position, split orientation and proportions, and keyboard focus. They can include the hidden scratch
canvas, which remains shared across every workspace. Named workspaces automatically update
reading positions, tab order, selected PDFs, and split layout (including swaps,
divider size, orientation, and focus). Changes are checked every second and
saved before switching workspaces. Use **Cmd+Shift+S** to add or remove PDFs
from the saved tab list. Opening a temporary PDF leaves the saved selection intact.

The floating picker uses the same Vim controls as document search: `i` to search,
Escape to return to normal mode, `j`/`k` and `gg`/`G` to navigate, Enter to open.
**Previous session (automatic)** restores the layout you had immediately before
the last workspace switch, including an unnamed set of tabs. Missing PDFs are skipped; a pane whose PDF is unavailable opens the blank canvas.
Saved workspace paths remain intact until you explicitly save over the workspace,
so files on temporarily disconnected drives can return on a later load.

In the workspace picker, **Cmd+Delete** removes the selected saved layout, including
while searching or editing the search. It selects the next result and leaves the
open PDFs and annotations untouched. The automatic Previous session entry can
also be removed; switching workspaces creates a new recovery entry.

Layouts are stored in `workspaces.json` in Sioyek's application-data directory
(on macOS, `~/Library/Application Support/sioyek/`). This file contains paths and
view settings, not copies of PDFs or drawings.

### PDF canvases and mouse controls

Press `Space c` on a PDF to open its canvas in the other pane. Switching tabs
leaves that canvas in place. Press `Space c` again to show the new PDF's canvas,
or to close the split if it already shows the matching pair. With two PDFs
visible, the focused PDF stays open and its canvas takes the opposite pane.
The workspace keeps its name and numbered tabs, and saves the split as usual.

Each canvas uses the shared canvas's 100-page format with its own drawings,
images and view position. Back up the `canvas/local` folder with the global
canvas. The association uses the resolved PDF path, so rebuilding at the same
path keeps notes and moving or renaming the PDF gives it a new canvas.

On macOS, middle-click toggles drawing. While reading, mouse button 5 goes up
one page and button 4 goes down one page. While drawing, mouse button 4 (Back)
switches between pen and lasso. Hold button 5 (Forward), move toward a color
and release to apply it to the selection or pen.

### Blank canvas

Cmd+T opens one persistent **100-page** blank PDF, shared across windows and panes. It has no
number or label in the tab bar and stays out of the recent documents picker and library.
Both global and per-PDF canvases appear in Ctrl+Tab and work with `a` in each pane.
They never take a numbered tab slot.
Repeated Cmd+T reuses it. Closing the last PDF with Cmd+W returns to the canvas;
Cmd+W on the canvas returns to the most recently active PDF tab, keeping the
canvas and its drawings saved. If no PDF tabs remain, the canvas stays open.
Use the document pickers to open real PDFs.

Press Cmd+V to paste a clipboard image or copied image file. With several pages
visible, point at the page you want in the active pane. The image appears in
the center of its visible area. If the pointer is outside the pages, Sioyek
uses the page with the largest visible area.
Drag to move it, drag a corner to resize, or press Escape to deselect. Option+V
lets you select it again. Images are saved with the drawings, separately from
the PDF, and scaled down to at most 2048 pixels on the longer side. Pen strokes
appear above images. The `p` key still pastes from the drawing register.

Use the usual page navigation (`d`/`l`, `gg`/`G`) to move around the canvas.
Existing one-page canvases expand automatically, preserving page-one drawings and
keeping the original PDF as `blank.pdf.before-expansion`.

Draw with the usual pen and eraser shortcuts. Finished strokes, undo and redo
are saved automatically. The PDF and its drawing sidecar live in the `canvas`
folder inside Sioyek's application-data directory (on macOS,
`~/Library/Application Support/sioyek/canvas/`). Back up the whole folder: the
strokes are in `blank.pdf.sioyek.drawings`, separate from `blank.pdf`. Rebuilds
do not replace these files. An existing personal PDF named `blank.pdf` is untouched.

## Select PDF text with Vim motions

Outside text fields and PDF caret mode, **`yy`** copies the current PDF’s full, shell-quoted path, respecting local path aliases (`copy_file_path`).

Press **`i`** to place a normal-mode caret near the center of the focused pane
(or at a visible selection endpoint). This uses the `text_caret` command and does not depend on the mouse position.

Click text to place a normal-mode caret; without a caret, PDF navigation works as usual.
Press **`v`** to begin selecting, or press it without clicking to start near the mouse or viewport center.
Use **`h/j/k/l`**, **`w/b/e`**, **`0/^/$`**, and **`gg/G`**; counts such as **`3w`** work too.
**`iw/aw`** select the current word without/with whitespace, and **`o`** switches the moving endpoint.
Press **`v`** again to move just the caret, then **`v`** to start a new selection there.
**`y`** or **Cmd+C** copies a selection and returns to the normal caret. **`yy`** copies the current line; **`3yy`** copies three lines.
**Escape** clears visual selection first, then removes the caret to restore PDF navigation. **Enter** exits with the selection available for highlighting.
It starts from existing selected text, text under the mouse, or the center of the focused pane.
This works across pages and in either split pane. The command is `visual_select`.

## Jump from a PDF to LaTeX source

When a LaTeX build fails, a red badge shows the first reported source
file, line and error message. Press **`se`** (`goto_latex_error`) to jump
there in the editor using inverse search. The badge clears when the log
is clean. This works even if the PDF hasn't changed. Keep the matching
`.log` beside the PDF and compile with `-file-line-error` (VimTeX's
latexmk default). Errors without a file and line cannot be shown.

Press **`so`** (`open_latex_source`) to open the focused PDF's main `.tex` file.
On macOS, if a VimTeX session in WezTerm already displays that file, Sioyek
focuses its window, tab and pane at the existing cursor position and starts
continuous compilation if it is stopped.
Otherwise a new WezTerm tab starts Neovim in the source directory and runs
`:VimtexCompile!` to start continuous compilation. This also works when the
editor is closed. Sioyek checks the compiler's `.fls` and SyncTeX files, then
looks for a matching filename beside the PDF or one level above a build folder.
When you open a renamed PDF symlink, the tab keeps the link name. Source jumps,
label and source copying, and build errors use the target PDF's project files.

On macOS, **Cmd+click** the PDF text to open the corresponding source location.
Press **`sd`** in either pane to show two kinds of hints. Type the letters at
the start of a line to jump to its source. Type the letters beside a LaTeX
label on the right to copy its key. For example, `\label{fig:walk}` copies
`fig:walk` for pasting into `\ref{…}`. **Escape** dismisses the hints.

Select PDF text with the mouse or `v` and press **Shift+Y** to copy the
corresponding LaTeX source. A selection inside a display equation copies the
enclosing display, including its delimiters. SyncTeX often maps text to whole
source lines, so a selection can include extra text. Select from one `.tex`
file at a time. If the lookup fails, the clipboard stays unchanged.

Sioyek reads the `.aux` file beside the PDF and uses `hyperref` destinations
to place labels. It can also locate literal `\label{…}` commands using local
`.tex` files and SyncTeX. Cmd+click works while drawing without leaving ink.
The existing SyncTeX right-click mode remains available.

Compile with SyncTeX enabled (`-synctex=1`) and keep the `.synctex.gz` file
beside the PDF. VimTeX enables this in its default latexmk configuration:
open the PDF using `:VimtexView` so it supplies the callback to the existing
editor. For another editor, configure `inverse_search_command`, using `%1`
for the source path, `%2` for its line and `%3` for its column. Quote `%1`
when it is a separate command argument. A rotated PDF must be rotated back
before inverse search.

### Friendly paths

`path_aliases` lists preferred folder paths, separated by semicolons. Put it in
`~/.config/sioyek/prefs_local.config`, since these folders belong to the local
computer. For example:

```
path_aliases ~/Documents/university; ~/Books
```

When a folder is a symlink, document pickers and the recent-tab switcher show
that friendly path instead of its resolved target (such as an iCloud directory).
The most specific matching target wins; missing folders are ignored. Canonical
paths remain in use internally for history, tabs and annotations.

In document pickers, `yy` copies the friendly absolute path. On macOS/Linux,
paths containing spaces or shell metacharacters are quoted automatically for
pasting into a terminal. Workspace and command names are copied unchanged.
This setting is intentionally absent from the shared `prefs_user.config`.
`prefs_local.config` is ignored by Git and must be configured separately on each Mac.

Use `:` → `move_to_trash` to move the current PDF to the system Trash. An
in-app confirmation defaults to Cancel. On success, the PDF closes in all
windows and is removed from recents. Restore the file from Trash to recover it;
its Sioyek annotation files are kept in place. The shared blank canvas is protected.

The floating tab bar can be positioned with `: select_tab_bar_position`.
Choose top or bottom, aligned left, center, or right. The default is `top_center`.
The choice is saved as `tab_bar_position` in `prefs_local.config` and restored
on startup. Tab visibility (`st`) remains independent of its position.

### Typst inverse search

`sd` labels visible lines in Typst PDFs too; choose a label to jump into the
Neovim instance that compiled the document. Cmd+click uses the same lookup.
LaTeX PDFs continue to use SyncTeX.

Install Tinymist with `python3 ~/.config/sioyek/commands/install_tinymist.py`,
then restart Neovim after updating its configuration. Save a `.typ` file to
compile, or use Space L O to compile and open the PDF. The Neovim integration
uses Tinymist for both compilation and source lookup, preserving `sys.inputs`.
It records the PDF, source hashes, compiler arguments, and editor connection in
`~/.cache/sioyek/typst/`. Changed PDFs or sources require another compilation;
the editor must still be running. A short-lived loopback preview resolves each
jump without opening a browser, and exits afterward.

Standalone `typst compile`/`typst watch` outputs have no registration. For custom
workflows, run `typst_source.py compile main.typ --server <Neovim-server>` (with
optional `--input key=value` arguments). The source's parent directory is the
project root, and the PDF is written beside the source.
