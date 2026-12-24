<div align="center">

# Piterflix

**Watch films and series from your own Jellyfin server on an Android phone, also without a network.**

🇬🇧 English · [🇵🇱 Polski](README.pl.md)

[![CI](https://github.com/pi0trdotsys/piterflix-android/actions/workflows/build.yaml/badge.svg)](https://github.com/pi0trdotsys/piterflix-android/actions/workflows/build.yaml)
[![Release](https://img.shields.io/github/v/release/pi0trdotsys/piterflix-android?include_prereleases)](https://github.com/pi0trdotsys/piterflix-android/releases)
![Android 9+](https://img.shields.io/badge/Android-9%2B-3DDC84?logo=android&logoColor=white)
[![License](https://img.shields.io/github/license/pi0trdotsys/piterflix-android)](LICENSE)

[**Download**](https://github.com/pi0trdotsys/piterflix-android/releases) · [README of Findroid](UPSTREAM_README.md)

</div>

Piterflix is a client for a [Jellyfin](https://jellyfin.org) server that you run yourself. It is based on
[Findroid](https://github.com/jarnedemeulemeester/findroid): playback, downloads and offline mode come from there, and Piterflix adds
its own dark, red-and-black look in the style of streaming services. The app contains no films, so you need a server with your own library.

It is a beta. See [Project status](#project-status) for what has not been tested yet.

## Features

- **Your own library**: browse and play the films and series on your Jellyfin server.
- **A cinema look**: one large featured title on the home screen, a dark theme from the start, red accents and tighter corners.
- **Downloads**: save a film or an episode from its page and find it later under **Downloads**.
- **Offline mode**: one switch in the settings lets you watch without a connection to the server.
- **Original quality**: files play directly, without transcoding, so the phone has to support their format.
- **Two players**: ExoPlayer by default, and an experimental mpv player that supports more video, audio and subtitle formats.
- **Skipping**: a button or automatic skipping for intros, recaps and credits that the server has marked.
- **Easy seeking**: chapter markers, preview images on the time bar and gestures for volume, brightness and seeking.
- **Picture-in-picture**: the film keeps playing in a small window while you use another app.
- **Next to Findroid**: Piterflix has its own package name, so both apps can be on one phone.

Formats and codecs are listed in the [README of Findroid](UPSTREAM_README.md#features).

## Getting started

### Requirements

- A phone with Android 9 or newer.
- A Jellyfin server. Findroid, and so Piterflix, asks for version 12.0 or newer.

### Install

1. Open [Releases](https://github.com/pi0trdotsys/piterflix-android/releases) and download one APK: `arm64` for most phones, `armv7` for
   older 32-bit ones.
2. Open the file on the phone and allow the installation when Android asks.
3. Add the address of your server and sign in. The app also shows the servers it finds in your local network.

The files in Releases are test versions, signed with a debug key. They install as `eu.prosinski.piterflix.debug`; the final version will
be `eu.prosinski.piterflix`, so it will appear next to the test one.

### Update

Download the newer APK from Releases and install it over the old one.

### Build from source

You need JDK 17, the Android SDK with API 37 and Build Tools 37.0.0, and the variables `ANDROID_HOME` and `JAVA_HOME`.

```bash
./gradlew :app:phone:assembleLibreDebug       # macOS and Linux
.\gradlew.bat :app:phone:assembleLibreDebug   # Windows
```

The APKs appear in `app/phone/build/outputs/apk/libre/debug/`, signed with the debug key of your computer. A production release needs its
own permanent key.

## Watching offline

1. Sign in to the server and open a film or an episode.
2. Download it from its page. It appears under **Downloads**.
3. When the server is out of reach, turn on **Offline Mode** in the settings.

## Privacy

The app connects to the Jellyfin server that you add. While you add one, it looks for servers in the local network. There are no
analytics and no ads. Links, such as trailers, open outside the app. The [PRIVACY](PRIVACY) file is the policy of Findroid, and the link
in the app leads to that policy in the Findroid repository.

## Tech stack

Kotlin, Jetpack Compose with Material 3, Media3 ExoPlayer, libmpv, the Jellyfin Kotlin SDK, Room, Hilt and WorkManager.

## Development

- `app/phone`: the phone app, with most of the changes made for Piterflix. `app/tv` is the TV app from Findroid; it is not in the
  Piterflix releases and keeps the package name of Findroid.
- `core`, `data`, `settings`, `setup`: shared code, the database, settings and adding a server.
- `modes/film`, `player`: the library screens and the players.
- Piterflix starts from Findroid commit `f7d090f7814c7aa6e1e19fe319fe15f4e6e01ce4`.

Every push and pull request builds the debug APKs. Changes in Kotlin files also go through a formatting check.

## Project status

Beta. The app builds, and the name, metadata and signatures of the released APKs were checked. Still to do: a test on a real phone with a
real film, covering the download, playback without a network and a restart of the app while offline.

The look is inspired by streaming services and does not claim to copy Netflix screen by screen. Two labels on the home screen are always
in Polish.

## License

GPL-3.0, see [LICENSE](LICENSE). This repository holds the complete source code of the Piterflix APKs.

Piterflix is based on [Findroid](https://github.com/jarnedemeulemeester/findroid) by Jarne Demeulemeester. Its original README, with
credits for the logo and trademarks, is kept in [UPSTREAM_README.md](UPSTREAM_README.md).
