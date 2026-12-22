# Oxide20

A tabletop role-playing game for a GM and a few players, over the internet. To download it, see pictures and system requirements: **https://thadoom.github.io/oxide20/**

This repository holds the installers (under Releases), the site, and the packs: stories, creatures and rules made by players. In the game they are under Create, Library, and on the site in [the list of packs](https://thadoom.github.io/oxide20/listing/).

[Italiano](#in-italiano)

## Add your pack

You need a GitHub account.

1. Make the pack. In the game: Create. Without the game: fill in the top of [oxide20-run-template.txt](oxide20-run-template.txt) and give the file to an AI. For the images: [oxide20-image-template.txt](oxide20-image-template.txt), with [oxide20-style.png](oxide20-style.png) as a sample of the style.
2. Put it in a folder with the same name as its `id`: `my-pack/pack.json`, and the images in `my-pack/art/`.
3. Fork this repository, open the folder `packs`, choose Add file, Upload files, and drag your folder there.
4. Open a pull request. The check takes a few minutes and writes what is wrong, if anything.

A person reads every pack before it goes in.

`pack.json` must have `name`, `description`, `author` and `license`. If you have no licence in mind, `CC BY 4.0` lets others share and change your work if they name you. The `id` belongs to whoever uses it first.

To update a pack, change its files and raise `version`: the game offers the update only when that changes.

## What does not go in

- Texts, names or images taken from books, games or artists without permission.
- Content that is sexual, or that attacks real people.

A pack holds data, not programs. To report one, open an issue.

## In italiano

Un gioco di ruolo da tavolo per un Master e qualche giocatore, via internet. Per scaricarlo, vedere le immagini e i requisiti: **https://thadoom.github.io/oxide20/it/**

Qui ci sono gli installer (in Releases), il sito e i pacchetti: storie, creature e regole fatte dai giocatori. Nel gioco sono in Crea, Libreria, e sul sito [nell'elenco dei pacchetti](https://thadoom.github.io/oxide20/it/listing/).

### Aggiungi il tuo pacchetto

Ti serve un account GitHub.

1. Fai il pacchetto. Con il gioco: Crea. Senza il gioco: compila l'inizio di [oxide20-run-template.txt](oxide20-run-template.txt) e dai il file a un'IA. Per le immagini: [oxide20-image-template.txt](oxide20-image-template.txt), con [oxide20-style.png](oxide20-style.png) come esempio dello stile.
2. Mettilo in una cartella con lo stesso nome del suo `id`: `my-pack/pack.json`, e le immagini in `my-pack/art/`.
3. Fai il fork di questo repository, apri la cartella `packs`, scegli Add file, Upload files, e trascina lì la tua cartella.
4. Apri una pull request. Il controllo dura qualche minuto e scrive cosa non va, se c'è qualcosa.

Ogni pacchetto viene letto da una persona prima di entrare.

`pack.json` deve avere `name`, `description`, `author` e `license`. Se non hai in mente una licenza, `CC BY 4.0` permette agli altri di condividere e cambiare il tuo lavoro se citano il tuo nome. L'`id` è di chi lo usa per primo.

Per aggiornare un pacchetto cambia i file e alza `version`: il gioco propone l'aggiornamento solo quando cambia quella.

### Cosa non entra

- Testi, nomi o immagini presi da libri, giochi o artisti senza permesso.
- Contenuti sessuali, o che attaccano persone vere.

Un pacchetto contiene dati, non programmi. Per segnalarne uno apri una issue.

## For the maintainer

`tools/ordalia-pack.exe` is the checker of the game. When the pack format changes, build it again in the repository of the game and copy it here:

```powershell
$env:RUSTFLAGS = "--remap-path-prefix=$HOME=home"
cargo build --release -p ordalia-core --bin ordalia-pack --target-dir target/pack-public
```

The first line keeps the name of your user folder out of the program. The result is in `target/pack-public/release`.

Merge with Squash: the author of the first commit in a folder owns its `id`. After a merge the packs are published on GitHub Pages in a few minutes.

The site is made by `tools/site.py` from `site/`; the words are in `site/words.json`. To see it here:

```
tools/ordalia-pack.exe library packs out/listing
gh api repos/thadoom/oxide20/releases/latest > release.json
python tools/site.py out release.json
python -m http.server --directory out
```

A new version of the game is published by `installer/release.ps1`, in the repository of the game. The installer must be called `Oxide20-Setup.exe` and the tag `v1.2.3`: the site and the game look for those names.
