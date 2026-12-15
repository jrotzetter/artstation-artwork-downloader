# ArtStation Artwork Downloader

[![GitHub Release](https://img.shields.io/github/release/jrotzetter/artstation-artwork-downloader?include_prereleases=&sort=semver&color=blue)](https://github.com/jrotzetter/artstation-artwork-downloader/releases/ "View releases")
[![License](https://img.shields.io/badge/License-MIT-blue)](#license "View license summary")
[![Issues - artstation-artwork-downloader](https://img.shields.io/github/issues/jrotzetter/artstation-artwork-downloader)](https://github.com/jrotzetter/artstation-artwork-downloader/issues "View open issues")
[![Made with Python](https://img.shields.io/badge/Python->=3.14.0-blue?logo=python&logoColor=white)](https://www.python.org/ "Go to Python homepage")

## Overview
This is a simple Tkinter GUI application for downloading artwork projects from [ArtStation](https://www.artstation.com/). It was initially written as an exercise in webscraping and creating GUI applications with Tkinter.

While there exist other more sophisticated tools with support for many more image hosting sites (e.g. [gallery-dl](https://github.com/mikf/gallery-dl)), at the time of writing none allowed for the **selection of output image size** in an easy to use GUI application.

## Features

- Choose the image dimensions from a predefined list provided by ArtStation
- Get a list of artworks featured on a project page
- Add or remove individual artworks from the artworks list
- Select which images to download by clicking on them in the list
  - Option in context menu (opened through right-click, or Control-click on macOS) to select or deselect all artwork URLs
  - Option in context menu to invert selection of artwork URLs
  - Option in context menu to copy the file name of a single selected URL to the clipboard
- Specify a custom file name
  - Files will be numbered sequentially except when only one file is to be downloaded
  - The original file name can be included anywhere in the custom file name by using the pattern `$N`
  - The location of a digit/number in the custom file name can be specified by using the pattern `$#` (if omitted, numbers will be appended at the end)
  - The starting counter for the custom file name can be set by including the pattern `$#{d+}`, where `d+` represents one or more digits
- Option to skip, rename or overwrite a file if one with the same name already exists in the specified download directory
- Alternatively, skip the download of all files that already exist
- Context menu (Select All, Copy, Paste, Clear) on project URL/ID and custom file name entry fields
- Download results will be displayed for each file
  - A downloaded file can be shown on disk in OS-specific default file explorer by selecting it in _Download Status_ and clicking the option in the context menu (opened through right-click)
- Light mode/dark mode switch
- Save location, image dimension and theme are remembered between sessions

## How to use:

> [!WARNING]
> Repeated downloads of a large number of files in too short amount of time might cause you to be IP banned from ArtStation. Be careful not to overdo it!

![GUI preview](preview.png)

1. Select image dimensions (small, medium, large, 4k, 8k)
1. Select target directory to download images to
1. Paste hash ID (found after artstation.com/artwork/*hashid*)
1. Load a project's JSON data (use Fallback Method if an error is encountered)
1. Select which images are to be downloaded
1. (Optional) Enter a custom file name (files will be numbered sequentually)
1. Download images

> [!TIP]
> If `8k` is selected (the default setting), images will always be downloaded at the best possible quality and size, even if the actual image is not available at 8k.

## Installation

### From a release (recommended)
Download the latest release from the [Releases page](https://github.com/jrotzetter/artstation-artwork-downloader/releases/latest). No Python or other dependencies required.

#### Windows
Unpack the zip file and double-click `artstation-downloader.exe`.

> [!NOTE]
> - Windows **SmartScreen** may show a "Windows protected your PC" warning on first launch because the executable is not code-signed. Click **More info** &rightarrow; **Run anyway**.
> - Some **antivirus** software may flag the executable as a false positive. ⁠ If this happens, add an exclusion for the executable in your antivirus settings.

#### Linux (x86_64)
Unpack the archive, change permissions on the executable, and run it:

```bash
# Replace x.x.x with the downloaded version from the Releases page
tar -xf artstation-downloader-x.x.x-linux-x86_64.tar.xz
chmod +x artstation-downloader/artstation-downloader
./artstation-downloader/artstation-downloader
```

> [!NOTE]
> Requires glibc &ge; 2.43 (Ubuntu 26.04+, Debian 14+, Fedora 44+).
> If your system has an older glibc, build from source instead.   

### From source
For contributors or if you need the latest **development** version:

1. Clone the repository or download the zip file
2. Ensure that [uv](https://docs.astral.sh/uv/getting-started/installation/) is installed
3. Navigate to the project directory in your command line interface (CLI) of choice
4. Run `uv sync`. This command automatically creates the virtual environment (.venv) if it does not exist and installs all dependencies specified in the pyproject.toml and locked in the uv.lock file.
5. Execute the main script: either `uv run artstation-downloader` or `python -m artstation_artwork_downloader.main`

## Removal
There is no uninstaller. To completely remove the app, simply delete the
folder you extracted it to. Settings and the log file are stored in that
same folder.

## Disclaimer
This program is intended for personal, non-profit use only and is not optimized for large-scale, high-volume scraping of files. Please source your data for training AI models ethically. Publicly available datasets for experimentation with machine learning and deep learning can be found on [Kaggle](https://www.kaggle.com/datasets).

## License
Released under [MIT](https://choosealicense.com/licenses/mit/) by
[@jrotzetter](https://github.com/jrotzetter)

This license means:

- You can freely copy, modify, distribute and reuse this software.
- The _original license_ and copyright notice must be included with copies of this software.
- Please _link back_ to this repo if you use a significant portion of the source code.
- The software is provided “as is”, without warranty of any kind.

