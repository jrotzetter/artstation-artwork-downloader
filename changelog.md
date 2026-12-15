# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/2.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.6.0] - 2026-12-15
### Added
- Save location, selected image dimension, light/dark theme, and the "skip existing files" checkbox are now remembered between sessions. Settings are stored in `settings.json` in the app directory.

### Fixed
- Cancelling the "Select save location" dialog cleared the previously selected save location. It is now kept, and the dialog opens in the current save location.
- When the custom filename pattern contained both `$#` and `$#{N}`, only the `$#{N}` placeholder was substituted and the bare `$#` was left literally in the filename. Now both are replaced by the current counter.

## [2.5.0] - 2026-11-26
### Added
- Stop button (disabled until a download is active) to cancel an in-progress download batch.
- Automatic retry with exponential backoff for transient network errors (timeouts, connection errors, 5xx responses).
- "Invert selection" option in the image list context menu.
- Partially downloaded files are now removed if the transfer fails, preventing corrupted files from remaining on disk.
- Context menu support on macOS (Control-click and multi-button mice).
- Context menu (Select All, Copy, Paste, Clear) on project URL/ID and custom name entry fields.
- Pre-built executables available as GitHub release assets for Windows and Linux (x86_64). No Python installation required.

### Fixed
- Closing the window mid-download could leave a truncated file on disk. The worker thread is now joined (with a timeout) before the window is destroyed.
- Loading project data to populate the image list crashed with an unhandled error when the JSON payload lacked an `"assets"` key. Now shows a warning dialog instead.
- Cache-busting query parameter was appended with `&` even when the URL had no existing query string, producing an invalid URL. Now uses `?` when no query parameters are present.
- Custom filename counter was not zero-padded for sequences exceeding 9 files (e.g. `img1...img9, img10, img11`), breaking lexicographic sort order. Digit width is now computed from the final counter value.
- A custom filename consisting entirely of characters illegal on Windows (e.g. `***`) passed the non-empty check but became an empty string after stripping, producing files with no name (only an extension, e.g. `.png`). Now falls back to default URL-derived naming.
- Worker thread no longer hangs indefinitely if a dialog handler raises an exception during a download batch.
- "Always skip existing files?" checkbox now takes effect immediately when checked mid-batch, instead of requiring one more rename dialog to appear first.

### Changed
- JSON fetching now uses a persistent session and retries on intermittent 403 and 5xx errors, improving reliability against Cloudflare/ArtStation bot-detection 403s.
- Renaming with an empty or whitespace-only filename now shows an error dialog instead of silently proceeding.
- Dark theme disabled/readonly fields now have correct visual hierarchy (they recede rather than appear more active) and improved text legibility.

## [2.4.4] - 2026-11-07
### Fixed
- Prevent concurrent download batches. Disable Download, Load, Clear, Add, and Remove buttons while a batch is in progress. Fixes the edge case where a double-click spawns two worker threads and two after-loops draining the same GUI queue.

### Changed
- Migrated from `pip` to [uv](https://github.com/astral-sh/uv) for dependency management (`requirements.txt` removed, replaced by `pyproject.toml` + `uv.lock`).

## [2.4.3] - 2026-11-07
### Fixed
- JSON fetches returning 403 (replaced `cloudscraper` with `curl_cffi`)
- UI freezing during image downloads (moved download loop to background thread)

### Changed
- Upgraded humanize, packaging, pywin32, show-in-file-manager, requests
- Upgraded transitive dependencies (charset-normalizer, idna, urllib3)

## [2.4.2] - 2026-10-27
### Fixed
- Bump `certifi` to 2026.10.23 to address eMudhra/emSign CA compromise

## [2.4.1] - 2026-09-21
### Fixed
- Sanitize custom filename to strip ASCII control and OS-invalid characters to prevent save failures from special characters

### Changed
- Replaced print-based debugging with logging; log output now written to `artstation_artwork_downloader.log`

## [2.4.0] - 2026-06-30
### Added
- Introduce custom themes to switch between light / dark mode
- Add support to fetch project artwork data either from hash ID or full ArtStation project URL
- Add help dialog explaining available patterns for file name customisation

## [2.3.0] - 2026-03-15
### Added
- Added context menu (right-click) option to:
  - copy file name (without file extension) from selected URL directly to clipboard
  - select all artwork URLs
  - deselect all artwork URLs
- The starting counter for the custom file name can now be set using the pattern `$#{d+}`, where `d+` represents one or more digits
- For single file downloads, a counter can be included in custom file names through the use of `$#` or `$#{d+}`

### Changed
- Files that are to be downloaded **must now be selected**, while unselected images are ignored

## [2.2.1] - 2026-03-09
### Fixed
- Fixed issue where using `$N` pattern in custom name with either a single file or multiple files without the `$#` pattern resulted in custom name with unedited $N being used

## [2.2.0] - 2026-03-25 *(Internal build only - no GitHub release)*
### Added
- Added button to clear the download log

## [2.1.2] - 2026-02-24 *(Internal build only - no GitHub release)*
### Fixed
- Fixed issue where using `$N` pattern in custom name resulted in only using the name of the very first file in the list, not the original name of the file being downloaded

## [2.1.1] - 2026-02-12
### Added
- Added prompt to download image at it's original dimension when available
- Insertion of selected image dimension into URL is now more dynamic, no longer requiring the pattern `/large/` to be present in the URL

### Changed
- Addressed the special case of GIF's, which must be downloaded at their given dimension

## [2.1.0] - 2026-02-03
### Added
- Added context menu (right-click) to _Download Status_ so a selected file can be viewed on disk with the OS-specific default file explorer after download (only Windows/Linux)
- The original file name can be included anywhere in the custom file name by using the pattern `$N`
- The location of a digit/number in the custom file name can be specified by using the pattern `$#` (if omitted, numbers will be appended at the end)

### Changed
- A number is no longer appended to the user-defined file name when only one file is to be downloaded

## [2.0.0] - 2026-01-14
### Added
- _File Exists_ window:
  - Added notification for file size differences between the file that is to be downloaded and an already existing file of the same name
  - Added button to allow overwriting the existing file of the same name
  - Added button to show the existing file on disk via the operating system's default file explorer
- _Download Status_ will now also include width and height of downloaded images, not just file size
- Added button to open download directory via the operating system's default file explorer

## [1.2.0] - 2026-01-11
### Added
- Added buttons to either append the URL of a single artwork to or remove selected artworks from the artworks list

### Changed
- Moved _Fallback Method_ to menubar at the top for preservation

## [1.1.0] - 2026-01-03
### Added
- Added button to the file renaming pop-up to skip not only the current file, but all other already existing files as well
- The number of successfully saved files is now displayed in the download status window

## [1.0.0] - 2026-01-03
### Added
- Initial release of feature complete artwork downloader with the following features:
  - Choose the image dimensions from the predefined list provided by ArtStation
  - Get a list of artworks featured on a project page
  - Exclude images from download by clicking on them
  - Specify a custom file name (it will be numbered sequentially)
  - Option to skip or rename a file if one with the same name already exists in the specified download directory
  - Alternatively, skip the download of all files that already exist
  - Download results will be displayed for each file

[2.6.0]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v2.6.0
[2.5.0]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v2.5.0
[2.4.4]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v2.4.4
[2.4.3]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v2.4.3
[2.4.2]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v2.4.2
[2.4.1]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v2.4.1
[2.4.0]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v2.4.0
[2.3.0]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v2.3.0
[2.2.1]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v2.2.1
[2.2.0]: https://github.com/jrotzetter/artstation-artwork-downloader/commit/c6311771a2a9ac2565d6e3e3369cdb6ad2c93d82
[2.1.2]: https://github.com/jrotzetter/artstation-artwork-downloader/commit/5b7c177bd8096b8b2ce7e7a72bcbf55eb669b805
[2.1.1]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v2.1.1
[2.1.0]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v2.1.0
[2.0.0]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v2.0.0
[1.2.0]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v1.2.0
[1.1.0]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v1.1.0
[1.0.0]: https://github.com/jrotzetter/artstation-artwork-downloader/releases/tag/v1.0.0
