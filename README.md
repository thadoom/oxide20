# Oxide20

A tabletop role-playing game for a GM and a few players over the internet, with an MCP server inside: your own AI can write the maps, the characters and the adventures.

**Pre-alpha.** Windows 10 and 11, free, no account. [Download](https://github.com/thadoom/oxide20/releases/latest), or see the [site](https://thadoom.github.io/oxide20/) with pictures and requirements.

[![A twenty-sided die stops on 20 and a sun of gilded paper opens behind it. Click to watch the teaser.](pictures/teaser-en.webp)](https://thadoom.github.io/oxide20/files/film/trailer-en.mp4)

The picture opens the teaser: just under a minute, all filmed in the game, version 0.2.0. The menu is different now.

<a href="https://discord.gg/9DBsmCFhP7"><img src="pictures/discord-en.webp" width="300" alt="Join us on Discord"></a>

Tried it? Tell me on [Discord](https://discord.gg/9DBsmCFhP7) what works and what does not, in any language. There you can also find people to play with, get help and show your packs.

[Italiano](#in-italiano)

## Bring your own AI

Oxide20 has an MCP server inside. MCP is the way programs like Claude Desktop and Claude Code use other programs, so your AI can work in the game by itself. As far as I know, this is the first tabletop RPG with an MCP server inside the game. I looked in December 2026: [MythX](https://github.com/protoLabsAI/mythx-mcp) and [Facet](https://github.com/fulcrum-tech-services/facet) are RPGs you play as text in the chat with the AI, Foundry VTT has add-ons made by other people, and Tabletop Simulator 2.0 has its own server but is a table without RPG rules. If you know an earlier one, [tell me](https://github.com/thadoom/oxide20/issues) and I will correct this.

You ask for "an adventure for four friends, one evening, set in a lighthouse", and the AI:

- reads the rules of the game, then writes maps, creatures, classes, items, heroes and whole stories;
- looks at a picture of each map it made, to find the rooms nobody can reach;
- has the game play every fight forty times, to see whether the heroes can win;
- saves the result, which the game refuses if something in it is wrong.

In the game open Create, then "With your AI": a button connects Claude Desktop, and for the others there is a line to copy. If your AI does not know MCP, "Copy and paste" gives you a request for any chat and checks the answer.

![The page of the game where you write an idea and take the request to your AI](pictures/ai-en.webp)

### Where your things go

What you and your AI make stays on your PC, in `Documents\Oxide20`. The game does not send it to me, and I do not train any AI with it. It leaves your PC when you decide so: the people who join your table receive the packs you play with, and a pack gets into this library only if you send it.

The chat with your AI is another matter. What it reads and writes goes to the company that runs it, under the settings of your account there.

The game has no AI of its own and works without one.

## One table, several screens

- **Phone.** Scan a code and your sheet opens in the browser of your phone, with the bag, the journal and the dice. No app: the phone only has to be on the same network as the PC.
- **TV or second screen.** The GM opens a second window for the TV or the projector. It shows what the heroes can see and nothing else.
- **At a distance.** The others join with a code. Everything goes through an encrypted relay, so nobody at the table sees your IP address. Voice chat is in the game.

<img src="pictures/phone-en.webp" width="260" alt="A character sheet on a phone: hit points, defence, abilities and the button to end the turn">

## At the table

The world is cut paper on a 3D table, with rivers, weather and light that the GM changes during the game. The GM's computer decides every result, and hidden creatures are never sent to the players' computers. Dice are locked with a hash before the roll, so not even the GM can choose a number. With Ctrl+Z the GM takes back the last thing that happened.

There are five stories to play, all in English and Italian, and the fifth edition rules from the SRD 5.1 for your own campaign, up to level 10. You can bring maps drawn elsewhere: from `.dd2vtt` and `.uvtt` files the walls, doors and lights come too.

## What is in the download today

The public version is 0.3.0. It has everything on this page: the AI, the voice chat, the phone, the window for the TV and the five stories. It adds a waiting room, so friends join before the story begins, and a new menu. It cannot play with 0.2.1 or older, so everybody at the table needs the new one. It is a pre-alpha: expect bugs, and tell me on [Discord](https://discord.gg/9DBsmCFhP7) or [open an issue](https://github.com/thadoom/oxide20/issues) when you find one.

This repository holds the installers (under Releases), the site, and the packs made by players: in the game they are under Create, Library, and on the site in [the list of packs](https://thadoom.github.io/oxide20/listing/).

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

Un gioco di ruolo da tavolo per un Master e qualche giocatore, via internet, con un server MCP dentro: la tua IA può scrivere le mappe, i personaggi e le avventure.

**Pre-alpha.** Windows 10 e 11, gratis, senza account. [Scarica](https://github.com/thadoom/oxide20/releases/latest), oppure guarda il [sito](https://thadoom.github.io/oxide20/it/) con le immagini e i requisiti.

[![Un dado da venti si ferma sul 20 e dietro si apre un sole di carta dorata. Clicca per vedere il teaser.](pictures/teaser-it.webp)](https://thadoom.github.io/oxide20/files/film/trailer-it.mp4)

L'immagine apre il teaser: poco meno di un minuto, girato tutto nel gioco, versione 0.2.0. Il menu adesso è diverso.

<a href="https://discord.gg/9DBsmCFhP7"><img src="pictures/discord-it.webp" width="275" alt="Vieni su Discord"></a>

L'hai provato? Dimmi su [Discord](https://discord.gg/9DBsmCFhP7) che cosa funziona e che cosa no, anche in italiano. Lì trovi anche gente con cui giocare, aiuto, e un posto per mostrare i tuoi pacchetti.

### Porta la tua IA

Oxide20 ha dentro un server MCP. MCP è il modo in cui programmi come Claude Desktop e Claude Code usano altri programmi, quindi la tua IA può lavorare nel gioco da sola. Per quanto ne so, è il primo gioco di ruolo da tavolo con un server MCP dentro il gioco. Ho guardato a dicembre 2026: [MythX](https://github.com/protoLabsAI/mythx-mcp) e [Facet](https://github.com/fulcrum-tech-services/facet) sono giochi di ruolo che si giocano come testo nella chat con l'IA, Foundry VTT ha componenti aggiuntivi fatti da altri, e Tabletop Simulator 2.0 ha un server suo ma è un tavolo senza regole di gioco di ruolo. Se ne conosci uno arrivato prima, [dimmelo](https://github.com/thadoom/oxide20/issues) e correggo.

Tu chiedi "un'avventura per quattro amici, una serata, ambientata in un faro", e l'IA:

- legge le regole del gioco, poi scrive mappe, creature, classi, oggetti, eroi e storie intere;
- guarda un'immagine di ogni mappa che ha fatto, per trovare le stanze dove non si arriva;
- fa giocare al gioco ogni scontro quaranta volte, per vedere se gli eroi possono vincere;
- salva il risultato, che il gioco rifiuta se dentro c'è qualcosa di sbagliato.

Nel gioco apri Crea, poi "Con la tua IA": un pulsante collega Claude Desktop, e per gli altri programmi c'è una riga da copiare. Se la tua IA non conosce MCP, "Copia e incolla" ti dà una richiesta per qualsiasi chat e controlla la risposta.

![La pagina del gioco dove scrivi un'idea e prendi la richiesta per la tua IA](pictures/ai-it.webp)

#### Dove finiscono le tue cose

Quello che fate tu e la tua IA resta sul tuo PC, in `Documenti\Oxide20`. Il gioco non me lo manda, e io non ci addestro nessuna IA. Esce dal tuo PC quando lo decidi tu: chi entra al tuo tavolo riceve i pacchetti con cui giocate, e un pacchetto arriva in questa libreria solo se lo mandi.

La chat con la tua IA è un'altra cosa. Quello che legge e scrive va all'azienda che la gestisce, secondo le impostazioni del tuo account da loro.

Il gioco non ha un'IA sua e funziona anche senza.

### Un tavolo, più schermi

- **Telefono.** Inquadri un codice e la tua scheda si apre nel browser del telefono, con lo zaino, il diario e i dadi. Non c'è un'app: basta che il telefono sia sulla stessa rete del PC.
- **TV o secondo schermo.** Il Master apre una seconda finestra per la TV o il proiettore. Mostra quello che vedono gli eroi e nient'altro.
- **A distanza.** Gli altri entrano con un codice. Tutto passa da un relay cifrato, quindi nessuno al tavolo vede il tuo indirizzo IP. La chat vocale è nel gioco.

<img src="pictures/phone-it.webp" width="260" alt="Una scheda sul telefono: punti ferita, difesa, caratteristiche e il pulsante per finire il turno">

### Al tavolo

Il mondo è di carta ritagliata su un tavolo 3D, con fiumi, tempo e luce che il Master cambia durante la partita. Ogni risultato lo decide il computer del Master, e le creature nascoste non vengono mai spedite ai computer dei giocatori. I dadi vengono chiusi con un'impronta prima del tiro, quindi nemmeno il Master può scegliere un numero. Con Ctrl+Z il Master annulla l'ultima cosa successa.

Ci sono cinque storie da giocare, tutte in italiano e in inglese, e le regole della quinta edizione dall'SRD 5.1 per la tua campagna, fino al livello 10. Puoi portare mappe disegnate altrove: dai file `.dd2vtt` e `.uvtt` arrivano anche muri, porte e luci.

### Cosa c'è oggi nel download

La versione pubblica è la 0.3.0. Ha tutto quello che leggi in questa pagina: l'IA, la chat vocale, il telefono, la finestra per la TV e le cinque storie. In più ha una stanza d'attesa, così gli amici entrano prima che la storia cominci, e un menu nuovo. Non può giocare con la 0.2.1 o con quelle prima, quindi al tavolo serve la nuova per tutti. È una pre-alpha: aspettati dei bug, e quando ne trovi uno dimmelo su [Discord](https://discord.gg/9DBsmCFhP7) o [apri una issue](https://github.com/thadoom/oxide20/issues).

Qui ci sono gli installer (in Releases), il sito e i pacchetti fatti dai giocatori: nel gioco sono in Crea, Libreria, e sul sito [nell'elenco dei pacchetti](https://thadoom.github.io/oxide20/it/listing/).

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
