# Changelog

## 1.1.0

### Added

- An optional `loader` backend that uses the eSpeak NG library and voice data
  bundled in `espeakng-loader`, so no system-wide eSpeak NG is needed. Install
  it with `pip install "espeakng[loader]"`. Each utterance is synthesized in its
  own worker process, so `Speaker` objects do not affect each other.
- `Speaker(backend=...)`, which accepts `"auto"`, `"loader"` or `"cli"`, and the
  read-only property `Speaker.selected_backend`.
- `SpeechError` is raised when the loader backend fails. If a failed utterance is
  replaced by a new `say()`, the failure is logged as a warning on the `espeakng`
  logger instead.

### Changed

- The default backend is now `"auto"`. It uses the loader when `espeakng-loader`
  is installed and can serve the request, and the `espeak-ng` program otherwise.
  Without `espeakng-loader`, or with a custom `Speaker.executable`, speech still
  goes through the command-line program as in 1.0.5. Pass `backend="cli"` to
  always use it.

### Known limitations

- The worker process does not see changes made to `sys.path` at run time. If
  `espeakng-loader` is only importable because of such a change, use
  `backend="cli"`, or put its folder in `PYTHONPATH` before starting Python.

## Earlier versions

See the [GitHub releases](https://github.com/sayak-brm/espeakng-python/releases).
