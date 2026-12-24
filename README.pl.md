<div align="center">

# Piterflix

**Oglądaj filmy i seriale z własnego serwera Jellyfin na telefonie z Androidem, także bez sieci.**

[🇬🇧 English](README.md) · 🇵🇱 Polski

[![CI](https://github.com/pi0trdotsys/piterflix-android/actions/workflows/build.yaml/badge.svg)](https://github.com/pi0trdotsys/piterflix-android/actions/workflows/build.yaml)
[![Release](https://img.shields.io/github/v/release/pi0trdotsys/piterflix-android?include_prereleases)](https://github.com/pi0trdotsys/piterflix-android/releases)
![Android 9+](https://img.shields.io/badge/Android-9%2B-3DDC84?logo=android&logoColor=white)
[![License](https://img.shields.io/github/license/pi0trdotsys/piterflix-android)](LICENSE)

[**Pobierz**](https://github.com/pi0trdotsys/piterflix-android/releases) · [README Findroida (po angielsku)](UPSTREAM_README.md)

</div>

Piterflix to klient serwera [Jellyfin](https://jellyfin.org), który sam prowadzisz. Powstał na bazie
[Findroida](https://github.com/jarnedemeulemeester/findroid): stamtąd pochodzą odtwarzanie, pobieranie i tryb offline, a Piterflix dodaje
własny ciemny, czerwono-czarny wygląd w stylu serwisów streamingowych. Aplikacja nie zawiera żadnych filmów, potrzebujesz więc serwera
z własną biblioteką.

To wersja beta. Czego jeszcze nie sprawdzono, opisuje [Status projektu](#status-projektu).

## Funkcje

- **Własna biblioteka**: przeglądasz i odtwarzasz filmy i seriale ze swojego serwera Jellyfin.
- **Kinowy wygląd**: jeden duży polecany tytuł na ekranie głównym, od razu ciemny motyw, czerwone akcenty i mniej zaokrąglone rogi.
- **Pobieranie**: zapisujesz film lub odcinek z jego strony i znajdujesz go potem w zakładce **Pobrane**.
- **Tryb offline**: jeden przełącznik w ustawieniach pozwala oglądać bez połączenia z serwerem.
- **Oryginalna jakość**: pliki odtwarzają się bezpośrednio, bez transkodowania, więc telefon musi obsługiwać ich format.
- **Dwa odtwarzacze**: domyślnie ExoPlayer, a do wyboru eksperymentalny mpv, który obsługuje więcej formatów obrazu, dźwięku i napisów.
- **Pomijanie**: przycisk lub automatyczne pomijanie czołówek, streszczeń i napisów końcowych oznaczonych przez serwer.
- **Wygodne przewijanie**: znaczniki rozdziałów, podgląd na pasku czasu oraz gesty głośności, jasności i przewijania.
- **Obraz w obrazie**: film gra w małym oknie, gdy używasz innej aplikacji.
- **Obok Findroida**: Piterflix ma własną nazwę pakietu, więc obie aplikacje mogą być na jednym telefonie.

Formaty i kodeki wymienia [README Findroida](UPSTREAM_README.md#features).

## Jak zacząć

### Wymagania

- Telefon z Androidem 9 lub nowszym.
- Serwer Jellyfin. Findroid, a więc i Piterflix, wymaga wersji 12.0 lub nowszej.

### Instalacja

1. Otwórz [Releases](https://github.com/pi0trdotsys/piterflix-android/releases) i pobierz jeden plik APK: `arm64` dla większości telefonów,
   `armv7` dla starszych, 32-bitowych.
2. Otwórz plik na telefonie i zezwól na instalację, gdy Android o to zapyta.
3. Dodaj adres swojego serwera i zaloguj się. Aplikacja pokazuje też serwery znalezione w sieci lokalnej.

Pliki w Releases to wersje testowe, podpisane kluczem debug. Instalują się jako `eu.prosinski.piterflix.debug`; wersja końcowa będzie
miała nazwę `eu.prosinski.piterflix`, więc pojawi się obok testowej.

### Aktualizacja

Pobierz nowszy plik APK z Releases i zainstaluj go na starej wersji.

### Budowanie ze źródeł

Potrzebujesz JDK 17, Android SDK z API 37 i Build Tools 37.0.0 oraz zmiennych `ANDROID_HOME` i `JAVA_HOME`.

```bash
./gradlew :app:phone:assembleLibreDebug       # macOS i Linux
.\gradlew.bat :app:phone:assembleLibreDebug   # Windows
```

Pliki APK pojawią się w `app/phone/build/outputs/apk/libre/debug/`, podpisane kluczem debug z Twojego komputera. Wydanie produkcyjne
wymaga własnego, stałego klucza.

## Oglądanie bez sieci

1. Zaloguj się do serwera i otwórz film lub odcinek.
2. Pobierz go z jego strony. Pojawi się w zakładce **Pobrane**.
3. Gdy serwer jest niedostępny, włącz w ustawieniach **Tryb offline**.

## Prywatność

Aplikacja łączy się z serwerem Jellyfin, który dodasz. Podczas dodawania szuka serwerów w sieci lokalnej. Nie ma analityki ani reklam.
Odnośniki, na przykład zwiastuny, otwierają się poza aplikacją. Plik [PRIVACY](PRIVACY) to polityka Findroida, a link w aplikacji prowadzi
do niej w repozytorium Findroida.

## Technologie

Kotlin, Jetpack Compose z Material 3, Media3 ExoPlayer, libmpv, Jellyfin Kotlin SDK, Room, Hilt i WorkManager.

## Dla deweloperów

- `app/phone`: aplikacja na telefon i większość zmian zrobionych dla Piterflixa. `app/tv` to aplikacja telewizyjna z Findroida: nie ma jej
  w wydaniach Piterflixa i zachowuje nazwę pakietu Findroida.
- `core`, `data`, `settings`, `setup`: kod wspólny, baza danych, ustawienia i dodawanie serwera.
- `modes/film`, `player`: ekrany biblioteki i odtwarzacze.
- Piterflix zaczyna się od commita Findroida `f7d090f7814c7aa6e1e19fe319fe15f4e6e01ce4`.

Każdy push i pull request buduje pliki APK w wersji debug. Zmiany w plikach Kotlin przechodzą też sprawdzenie formatowania.

## Status projektu

Beta. Aplikacja się buduje, a nazwa, metadane i podpisy wydanych plików APK zostały sprawdzone. Do zrobienia: test na prawdziwym telefonie
z prawdziwym filmem, czyli pobieranie, odtwarzanie bez sieci i ponowne uruchomienie aplikacji w trybie offline.

Wygląd jest inspirowany serwisami streamingowymi i nie udaje kopii Netflixa ekran po ekranie. Dwa napisy na ekranie głównym są zawsze po
polsku.

## Licencja

GPL-3.0, zobacz [LICENSE](LICENSE). W tym repozytorium jest pełny kod źródłowy plików APK Piterflixa.

Piterflix powstał na bazie [Findroida](https://github.com/jarnedemeulemeester/findroid), którego autorem jest Jarne Demeulemeester.
Oryginalne README, razem z informacjami o logo i znakach towarowych, zostało w [UPSTREAM_README.md](UPSTREAM_README.md).
