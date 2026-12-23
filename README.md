# eSpeak NG TTS Bindings for Python3

Copyright 2016-2026 [Sayak B](https://sayakb.com/). Licenced under
[GNU GPLv3](https://opensource.org/licenses/GPL-3.0).

[![Python Version](https://img.shields.io/badge/Python-3-brightgreen.svg)](https://www.python.org/download/releases/3.0/)
![Linux](https://img.shields.io/badge/-Linux-brightgreen.svg)
![Windows](https://img.shields.io/badge/-Windows-brightgreen.svg)
[![FOSSA Status](https://app.fossa.com/api/projects/git%2Bgithub.com%2Fsayak-brm%2Fespeakng-python.svg?type=shield)](https://app.fossa.com/projects/git%2Bgithub.com%2Fsayak-brm%2Fespeakng-python?ref=badge_shield)

## Requirements

The default `backend="auto"` uses `espeakng-loader` when it is installed and
can serve the request, and otherwise falls back to the `espeak-ng`
command-line program. You can force a specific backend with `backend="loader"`
or `backend="cli"`.

The loader wheels currently support x86-64 and ARM64 Windows, Linux, and macOS.
The CLI backend requires the `espeak-ng` program to be installed and available
on `PATH`.

### Loader backend playback requirements

The bundled eSpeak NG library has no audio output of its own, so the loader
backend synthesizes a WAV file and plays it with a player that ships with the
operating system:

| Platform | Player                                                    |
|----------|-----------------------------------------------------------|
| Windows  | built in (`winsound`), nothing to install                 |
| macOS    | `afplay`, installed with macOS                            |
| Linux    | the first of `pw-play`, `paplay` or `aplay` found on `PATH` |

Desktop Linux systems normally have one of these; on a minimal system install
`pipewire-bin`, `pulseaudio-utils` or `alsa-utils`. Exporting with
`export_path` never needs a player.

When no player is found, `backend="auto"` uses the CLI backend for playback,
and `backend="loader"` raises `SpeechError`. The loader backend is not
available in frozen applications (for example PyInstaller builds); `auto`
uses the CLI backend there.

### CLI backend system requirements

#### Windows

The latest installers for eSpeak NG can be found [here](https://github.com/espeak-ng/espeak-ng/releases/latest).

The installed executable may need to be added to the system path.
([See here](https://www.howtogeek.com/118594/how-to-edit-your-system-path-for-easy-command-line-access/))

#### Ubuntu & Debian

```bash
sudo apt-get update
sudo apt-get install espeak-ng
```

#### Others

If eSpeak NG is not available in your package manager, you may need to compile
the binaries for your system. Refer to
[this page](https://github.com/espeak-ng/espeak-ng/blob/master/docs/building.md)
for more information.

## Installation

This library is available on [PyPI](https://pypi.org/project/espeakng/).

### Loader backend

Install the package with the loader extra to bundle the eSpeak NG shared
library and voice data. The default `Speaker()` will select it automatically:

```sh
pip install "espeakng[loader]"
```

The loader runs in an isolated child process, so multiple `Speaker` objects do
not overwrite one another's voice or speech settings.

### CLI backend

Install eSpeak NG using the platform instructions above, then install this
package without the loader extra:

```sh
pip install espeakng
```

If both backends are installed but you specifically want the CLI backend:

```python
mySpeaker = espeakng.Speaker(backend="cli")
```

`mySpeaker.selected_backend` tells you which backend the next spoken phrase will
use.

### Upgrading from 1.0.x

The default backend changed from the `espeak-ng` program to `"auto"`. Nothing
changes unless `espeakng-loader` is installed. See the
[changelog](https://github.com/sayak-brm/espeakng-python/blob/master/CHANGELOG.md)
for details.

### GitHub Releases

You can download the latest release for this library [here](https://github.com/sayak-brm/espeakng-python/releases/latest).

## Usage

First, we have to initialize a `Speaker`.

```python
import espeakng

mySpeaker = espeakng.Speaker()
```

And then use the `Speaker.say()` method to speak:

```python
mySpeaker.say('Hello, World!')
```

Calling `Speaker.say()` will interrupt any ongoing output from the same object
immediately.

Use the following code if you wish to wait for any ongoing speech to complete:

```python
mySpeaker.say('I am a demo of the say() method.', wait4prev=True)
```

---

### Changing speech properties

#### Pitch

By default the pitch is set at 50.

Change it by:

```python
mySpeaker.pitch = 70
```

#### Words per Minute (WPM)

By default WPM is set at 175.

Change it by:

```python
mySpeaker.wpm = 140
```

#### Voice

By default the voice is set to 'en'. The complete list of supported voices can
be found
[here](https://github.com/espeak-ng/espeak-ng/blob/master/docs/languages.md).

Change it by:

```python
mySpeaker.voice = 'es'
```

#### Export to .WAV file

By default, your text will just be spoken aloud, but if you want it to be written to a .WAV file, you can specify an `export_path` when calling the `say` function, as seen below:

```python
mySpeaker.say("Export this to a file", export_path="test.wav")
mySpeaker.wait()
```

`say()` returns before the file is complete, so call `wait()` before you read it.

### Errors

With the loader backend, `wait()` raises `espeakng.SpeechError` if the phrase
failed, for example because the voice does not exist:

```python
mySpeaker.say("Hello", voice="no-such-voice")
try:
    mySpeaker.wait()
except espeakng.SpeechError as error:
    print(error)
```

- `say(..., wait4prev=True)` also waits for the previous phrase. If that phrase
  failed, its error is raised and the new phrase is not spoken; call `say()`
  again to speak it.
- If you replace a failed phrase without waiting, the failure is logged as a
  warning on the `espeakng` logger and the new phrase is spoken.

The CLI backend does not raise these errors; `espeak-ng` prints them to the
terminal.

## Special thanks

- [MickeyDelp](https://github.com/MickeyDelp) for wordgap and amplitude controls, and other helper methods.
- [FlorianEagox](https://github.com/FlorianEagox) for the export to WAV file feature.
