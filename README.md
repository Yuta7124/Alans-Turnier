# Darkime

**Live:** https://yuta7124.github.io/Alans-Turnier/

Firebase ist bereits eingerichtet (Projekt `alans-turnier-dc34c`, Firestore in Frankfurt, Regeln aus `firestore.rules` veröffentlicht, Anmeldung mit E-Mail/Passwort aktiv). Die Zugangsdaten stehen in `config.js`.

Die Anleitung unten beschreibt die Einrichtung von Grund auf, falls du sie einmal neu machen musst.

**Spiele-App:** https://yuta7124.github.io/Alans-Turnier/spiele/ (Ordner `spiele/`). Eine eigene, private App für die eigenen Spiele: Plattform, Ziel (nur spielen oder 100 % Erfolge), Erfolge, Test mit Noten von 1 bis 10 und Fazit, Wunschliste mit den letzten 3 Angeboten und Kauf-Empfehlung. Cover kommen per Suche aus der Wikipedia (wie bei Videogames). Anmeldung mit E-Mail und Passwort (eigene Sitzung, unabhängig von der Turnierseite); die Daten liegen unter `spiele/{uid}/games` und sind nur für das eigene Konto lesbar. Dafür braucht es den Abschnitt „Spiele-App“ in `firestore.rules`. Lässt sich über `manifest.webmanifest` als App auf den Startbildschirm oder am PC installieren.

---

## Anleitung für GitHub Pages

Die Seite läuft kostenlos auf **GitHub Pages**. Die Daten (Spieler, Punkte, Quiz, Zufallsrad, Ankündigungen) liegen in einer kostenlosen **Firebase-Datenbank** von Google. So sehen alle Geräte live dasselbe, und deine Freunde können ohne Konto eigene Spieler anlegen und im Quiz selbst antworten.

Dauer: etwa 15 Minuten, am besten am PC.

## Dateien

| Datei | Wofür |
|---|---|
| `index.html` | Die komplette Seite |
| `en.js` | Die englischen Texte (wird nur geladen, wenn jemand English wählt) |
| `config.js` | Deine Firebase-Daten (trägst du in Schritt 1.5 ein) |
| `firestore.rules` | Die Sicherheitsregeln für die Datenbank (Schritt 1.4) |
| `.nojekyll` | Kleine Hilfsdatei für GitHub Pages (optional) |

---

## 1. Firebase einrichten

1. **Projekt anlegen:** Öffne [console.firebase.google.com](https://console.firebase.google.com), melde dich mit deinem Google-Konto an und klicke auf **Projekt erstellen**. Name zum Beispiel `alans-turnier`. Google Analytics brauchst du nicht.
2. **Datenbank anlegen:** Links unter **Build** auf **Firestore Database** → **Datenbank erstellen**. Standort `europe-west3 (Frankfurt)` wählen und **im Produktionsmodus** starten.
3. **Anmeldung aktivieren:** Links **Build** → **Authentication** → **Jetzt starten**. Unter **Anmeldemethode** die Methode **E-Mail-Adresse/Passwort** aktivieren und speichern. Dein Spielleiter-Konto legst du später direkt auf der Seite an.
4. **Regeln eintragen:** **Firestore Database** → Tab **Regeln**. Alles löschen, den kompletten Inhalt von `firestore.rules` einfügen und auf **Veröffentlichen** klicken. Du musst darin nichts ändern.
5. **Web-App registrieren:** Oben links auf das Zahnrad → **Projekteinstellungen** → ganz unten bei **Meine Apps** das Web-Symbol `</>` anklicken. Einen Namen eingeben, Firebase Hosting **nicht** anhaken, **App registrieren**. Firebase zeigt dir jetzt einen Block `firebaseConfig`. Übertrage die Werte (`apiKey`, `authDomain`, `projectId`, `storageBucket`, `messagingSenderId`, `appId`) in die Datei `config.js`.
6. **Domain freigeben:** **Authentication** → **Einstellungen** → **Autorisierte Domains** → **Domain hinzufügen** → `DEINNAME.github.io` (dein GitHub-Benutzername).

Optional, erst **nachdem** du dein Spielleiter-Konto angelegt hast (Schritt 3.2): Unter **Authentication** → **Einstellungen** → **Nutzeraktionen** die Registrierung (sign-up) ausschalten. Dann kann niemand weitere Konten anlegen. Nötig ist das nicht, weitere Konten bleiben ohnehin Gäste.

## 2. Auf GitHub Pages hochladen

1. Auf [github.com](https://github.com) oben rechts **+** → **New repository**. Name zum Beispiel `alans-turnier`, Sichtbarkeit **Public**, **Create repository**.
2. Auf **uploading an existing file** klicken und `index.html` und die ausgefüllte `config.js` hineinziehen (`.nojekyll` darf mit, muss aber nicht). Unten **Commit changes**.
3. Im Repository **Settings** → **Pages**. Bei **Source** „Deploy from a branch“, bei **Branch** `main` und `/ (root)` wählen, **Save**.
4. Nach 1–2 Minuten ist die Seite erreichbar unter
   `https://DEINNAME.github.io/alans-turnier/`

Das Repository ist öffentlich, aber nur der Programmcode. Die Daten stecken in Firebase und sind durch das Turnier-Passwort geschützt. Die Werte in `config.js` sind nicht geheim, das ist bei Firebase so gedacht.

## 3. Erster Start

1. Öffne deinen Link. Du siehst die Passwort-Abfrage.
2. Tippe auf **Spielleiter-Login**, gib deine E-Mail und ein neues Passwort (mindestens 6 Zeichen) ein und tippe auf **Konto anlegen**. Das erste Konto wird automatisch der Spielleiter. Mach das also gleich, sobald die Seite online ist. Später meldest du dich mit denselben Daten über **Einloggen** an.
3. Leg das **Turnier-Passwort** fest. Das bekommen deine Freunde.
4. Fertig. Unter **Optionen** findest du den Link zum Kopieren, das Preisgeld, die Quiz-Musik und das Turnier-Passwort zum Ändern.

## So funktioniert es für deine Freunde

- Sie öffnen den Link, sehen ein kurzes Intro, geben einmal das Turnier-Passwort ein (ihr Gerät merkt es sich) und sind sofort auf der Seite.
- **Einladungslink:** Ganz oben in den Optionen kopiert jeder mit einem Klick einen Einladungslink. Damit kommt man ohne Passwort auf den Server. Der Link gilt 24 Stunden, danach geht er nicht mehr (wer schon drin ist, bleibt drin).
- Jeder legt **seinen eigenen Spieler mit Foto** an (genau einen pro Gerät) und ist auf seinem Gerät automatisch dieser Spieler. Spieler für andere anlegen oder sich als fremder Spieler eintragen geht nicht.
- Oben links steht neben dem Logo, wie viele gerade **online** sind.
- **Quiz, Malen, Golf und Kartenwahn gehen jederzeit, auch ohne dich:** Unter „Spiele“ gibt es 3 Räume mit je bis zu 8 Spielern. Wer als Erster beitritt, ist Host: Er wählt Quiz, Malen oder Golf, stellt alles ein und startet. Die anderen sehen live mit. Im Quiz wählt, wer dran ist, das Feld und die Antwort selbst.
- Das Host-Gerät steuert Zeit und Ablauf. Geht der Host raus, übernimmt automatisch der Nächste im Raum. Ist das Host-Gerät länger weg (Handy aus), kann jemand „Host übernehmen“ drücken, nach 90 Sekunden passiert das automatisch. Der Host kann Spieler aus dem Raum nehmen.
- Links steht, wer gerade dran ist und wer danach kommt, rechts die Punkteführung, die sich live neu sortiert. 5 Sekunden nach jeder Antwort geht es automatisch weiter; mit **Anhalten** stoppt der Host das.

## Gut zu wissen

- **Passwort ändern** (Optionen → Turnier-Passwort): Alle Daten ziehen mit um, Gäste müssen danach einmal das neue Passwort eingeben.
- **Quiz-Themen:** Videospiele, Flaggen (mit Flaggenbild), Geschichte, Allgemeinwissen und Schätzfragen, je 20 Fragen pro Schwierigkeit. Bei Schätzfragen schiebt man einen Regler; richtig ist alles innerhalb der angezeigten Abweichung. Eigene Schätzfragen legst du im Quiz-Bereich unter „Schätzfragen“ an.
- **Acht Themen:** Vor jedem Quiz wählst du 3 bis 6 Themen fürs Spielbrett (Videospiele, Flaggen, Geschichte, Allgemeinwissen, Schätzfragen, Filme, Serien, Animes).
- **Spieleliste:** Hier steht, welche Spiele im Turnier vorkommen können, mit Status (geplant, vielleicht, gespielt, fällt raus), Art, Plattform, Modus, Spielerzahl, Dauer, Notizen und Cover-Bild. Die geplanten Spiele haben eine Reihenfolge (mit ↑ ↓ ändern), oben siehst du die geschätzte Spielzeit. Mit 🎡 landen Spiele im Zufallsrad. Gäste sehen die Liste, geben ihren Favoriten 🔥 Hype und können Spiele vorschlagen. Bei gespielten Spielen trägst du den Sieger ein.
- **Punkte vergeben (Admin):** Die Punkteliste links bleibt in ihrer Reihenfolge stehen, während der Admin mit +/− Punkte vergibt (`D.boardOrder`); das Treppchen aktualisiert sich sofort. Neu sortiert wird beim nächsten Öffnen des Highscores.
- **Highscore für Spieler:** Spieler sehen das Treppchen (Platz 1 bis 3) mit Punkten und ihren eigenen Punktestand (im Team-Modus den ihres Teams), aber nicht die Punkte der anderen. Am PC steht links der eigene Punktestand und darunter Platz 4, 5, 6 … nur mit Name (der eigene Platz ist markiert); auf breiten Bildschirmen (ab 1720 px) klebt diese Spalte ganz links am Bildschirmrand. Am Handy: oben der eigene Punktestand, darunter das Treppchen. Die Punkteliste mit +/− und die Stufen unter dem Treppchen sieht nur der Admin (`myScoreHTML`, `placesHTML`).
- **Admin-Lobby** (`ra`, `ADM_ID`): Unter Spiele sieht nur der Admin (nicht in der Spieler-Ansicht, die zeigt nur, was Spieler sehen) ganz vorne die „🛠️ Admin-Lobby“. Dort kann er alle Spiele mit Bots testen. Andere Spieler sehen sie nicht, können nicht beitreten oder zuschauen, und im Profil steht bei ihm dann nicht „Im Spiel“. Die Datenbank-Regeln lassen nur den Admin in diese Lobby schreiben.
- **Schätzfragen-Skala** (`estSpread`): Bei den eingebauten Schätzfragen liegt die richtige Antwort nicht mehr fast immer in der Mitte, sondern fest pro Frage irgendwo zwischen 10 % und 90 % der Skala (mal ganz links, mal ganz rechts). Die Skala wird dafür verschoben und wenn nötig breiter, damit „Regler an den Rand“ nie automatisch trifft. Jahreszahlen gehen höchstens bis 2030, Mengen nicht unter 0. Eigene Schätzfragen bleiben, wie du sie angelegt hast.
- **Turnierpunkte auf 0** (Admin): Im Highscore über der Punkteliste „🔄 Alle auf 0“ (dieselbe Aktion wie Optionen → Zurücksetzen → Alle Punkte löschen, `reset-points`). Löscht alle Einträge im Punkte-Verlauf.
- **Neu starten über Pause** (`pz-restart`, `PZ_RESTART`): Im Pause-Fenster kann der Host jedes laufende Raumspiel neu starten. Das Spiel beginnt sofort wieder von vorn (Countdown usw.), mit denselben Spielern und Einstellungen (wie „Nochmal“ bzw. „Start“; Einstellungen, die nicht im Spiel gespeichert sind, kommen vom Host-Gerät). Der alte Stand wird ohne Punkte verworfen.
- **Wer ist dran? (Kartenwahn, Schiffe versenken)** (`turnBarHTML`, `.turnbar`, `#turn-edge`): Großer Balken: eigener Zug = gold und pulsierend „🎯 DU BIST DRAN!“ plus goldener Leuchtrahmen um den ganzen Bildschirm; sonst Balken in der Farbe des Spielers mit Bild „… ist dran“. In der Spielerliste trägt, wer am Zug ist, ein „AM ZUG“-Schild (Kartenwahn) bzw. einen goldenen Rahmen. Schiffe versenken Krieg: Balken zeigt Ziel, ob du schießen musst, beschossen wirst oder auf wen noch gewartet wird.
- **Minigolf, einzelne Bahnen (nur Admin)** (`golf-pick`, `D.golfPick`, Set `pick`): Als Admin in der Golf-Einstellung Bahnen antippen, dann werden nur diese gespielt (z. B. nur Bahn 23 zum Testen). Spieler und die Spieler-Ansicht sehen das nicht.
- **Wer im Highscore steht:** nur Spieler, die sich beim Turnier mit „Ich bin dabei“ angemeldet haben (Check-in) oder seit dem Start dieses Turniers Punkte bekommen haben. Alte Punkte von früher zählen dafür nicht. Alle anderen auf dem Server werden nicht gezeigt (`standings`). Läuft kein Turnier, stehen alle mit Punkten drin.
- **Highscore-Treppchen:** Platz 1 bis 3 stehen auf dem Treppchen. Darunter kommen unter „Weitere Plätze“ Platz 4, 5, 6 … als kleine Stufen in einer Reihe, mit Bild, Name, Punkten und Preisgeld. Es sind so viele, wie Spieler bzw. Preisgeld-Plätze da sind (`podRestHTML`).
- **Notizblock am Zufallsrad (nur Admin):** Spiele außerhalb der Seite (z. B. Steam) mit Name und Beschreibung, wie sie funktionieren. Aufklappbar, bearbeiten und löschen. Gespeichert in `settings.wnotes`; Spieler sehen ihn nicht.
- **Aufbau:** Main-Menü, Turnier (Highscore, Zufallsrad, Spieleliste), Spiele (Quiz, Malen), Spieler und Optionen. Turnier hat oben eine Auswahl seiner Unterseiten; die Seite merkt sich, welche du zuletzt offen hattest.
- **Main-Menü:** Begrüßung mit Pixel-Figuren, darunter groß der Turnier-Status, die Spiele und die Ankündigungen (die haben keinen eigenen Tab mehr). Den Turnier-Status stellst du im Main-Menü mit „✎ Status ändern“ ein: kein Turnier, geplant (Datum, optional Uhrzeit mit Countdown) oder läuft gerade. Ist die Startzeit erreicht, steht dort von allein „Das Turnier läuft!“; am nächsten Morgen springt es auf „Aktuell ist kein Turnier geplant“. Neue Ankündigungen legst du dort mit „+ Neue Ankündigung“ an.
- **Name:** Die Seite heißt Darkime. Das Turnier selbst hat einen eigenen Namen (Optionen → Name des Turniers), Standard ist „Darkime Turnier“.
- **Spiele-Tab:** Zeigt die 3 Räume: wer drin ist, wer Host ist und was gerade läuft. Wer in einem Raum ist, sieht oben eine Leiste mit dem Raum und „Verlassen“. Du als Spielleiter kannst jedem Raum zuschauen und einen hängenden Raum zurücksetzen. Punkte übernehmen kannst nur du.
- **Eigene Begriffe und Fragen** (Malen-Wörter, Schätzfragen) legst nur du an, sie gelten dann in allen Räumen.
- **Malen** (wie skribbl.io): Wer dran ist, wählt eins von 3 Wörtern und malt es, alle anderen raten im Chat. Die Wörter sind nach Schwierigkeit sortiert und farbig umrandet: Leicht (grün), Mittel (orange), Schwer (rot). Schwere Wörter zählen mehr (Mittel ×1,5, Schwer ×2). Einstellbar sind Runden (1 bis 10), Zeit pro Bild (30 bis 240 Sekunden), welche Schwierigkeiten vorkommen, Buchstaben-Tipps und die Reihenfolge. 324 Begriffe sind dabei (110 leicht, 119 mittel, 95 schwer), eigene kannst du pro Schwierigkeit ergänzen. Zum Malen gibt es Stift, Radierer, Füllen, Formen (gerade Linie, Rechteck, Quadrat, Kreis) sowie Zurück und Vor (auch Strg+Z / Strg+Y); das Bild lässt sich als JPG speichern. Am Ende gibt es eine Galerie, jedes Bild darin auch als JPG; die Plätze 1 bis 3 bekommen automatisch 3, 2 und 1 Punkt im Raum-Highscore. Das Host-Gerät steuert die Zeit.
- **Auf dem Handy:** Hältst du das Handy während eines Spiels quer, zeigt die Seite nur noch das Spiel (beim Malen links die Leinwand, rechts Wort, Werkzeuge und Chat; beim Quiz Spielbrett und Frage groß). Mit ☰ kommst du an das Menü. Auf Android gibt es zusätzlich „Vollbild und quer“. Dreht sich der Bildschirm nicht, ist am Handy die automatische Drehung aus (iPhone: Ausrichtungssperre im Kontrollzentrum, Android: „Automatisch drehen“). Wer beim Malen dran ist, bekommt die drei Wörter als großes Fenster, egal wo er gerade auf der Seite ist.
- **Flaggenbilder** kommen von flagcdn.com, die Geräte brauchen also Internet (das brauchen sie für die Datenbank sowieso).
- **Sprache:** Beim allerersten Besuch wählt jeder zuerst Deutsch oder English, noch vor dem Intro. Das Gerät merkt sich die Wahl; ändern kann man sie jederzeit unter Optionen (die sehen jetzt alle, Gäste finden dort Sprache und Hintergrundmusik). Auf Englisch ist die ganze Seite übersetzt, auch alle eingebauten Quizfragen und Malbegriffe. Beim Malen zählt ein Begriff auf Deutsch und auf Englisch, so können gemischte Runden zusammen spielen. Was ihr selbst schreibt (Ankündigungen, Spieleliste, eigene Fragen und Begriffe), bleibt, wie es geschrieben wurde.
- **Turniersiege:** Im Tab Spieler steht statt Platz und Punkten, wie oft jemand schon ein Turnier gewonnen hat. Du zählst die Siege auf der Spielerkarte mit + und − hoch oder runter. Platz und Punkte stehen weiter im Highscore.
- **Vollbild:** Oben rechts neben „Live“ schaltet ein Knopf die Seite in den Vollbild-Modus und wieder zurück (oder Esc); dasselbe geht in den Optionen. Auf dem iPhone kann Safari das nicht, dort erklärt die Option den Weg über „Zum Home-Bildschirm“.
- **Im Spiel** stecken Kopfzeile und Raum-Leiste im ☰-Menü oben links (dasselbe ☰ schließt es wieder), damit das Spiel den ganzen Bildschirm hat. Golf passt komplett auf einen Bildschirm, ohne Scrollen; am Handy ist die Bahn bildschirmfüllend, oben links sitzen nur ☰ (Menü) und 🏆 (Punktetafel und Host-Knöpfe).
- **Event-Countdown:** In den letzten 5 Stunden eines Countdowns aus den Ankündigungen (und noch 1 Stunde danach) leuchtet seine Karte orange und bleibt dabei an ihrem Platz (kein großer Kasten mehr ganz oben; das Leuchten bleibt, bis die Ankündigung 24 Stunden nach dem Termin verschwindet), und die ganze Seite bekommt einen Neon-Sonnenuntergang-Look mit Palmen. Beim Anlegen eines Countdowns kannst du stattdessen „Normal“ wählen, dann bleibt nur ein schlichtes, dunkles Banner (so ist es beim Attack-on-Titan-3-Countdown). Mit dem Neon-Look läuft für alle die Synthwave-Musik „🌴 Neon Nights“ (wer sie während des Events umstellt oder stumm schaltet, behält das bis zum Ende); danach kommt wieder die eigene Musik. „Neon Nights“ bleibt danach als Musikstil zur Auswahl.
- **Spieler-Profile (Steam-Stil):** Im Tab „Spieler“ öffnet ein Tipp auf einen Spieler sein Profil: Kopfbereich mit Foto, Spruch, Status (online, offline oder „Im Spiel“, wenn er gerade in einem Raum spielt), „Dabei seit“, Level mit XP-Balken (XP für eingetragene, durchgespielte und 100-%-Spiele, Spielzeit, Screenshots, Clips und Turniersiege). Unter dem Namen (und auf jeder Spielerkarte in der Übersicht) stehen die Top 3 Lieblingsspiele: Jeder Spieler wählt im Spiel „Platz 1, 2 oder 3“, freie Plätze füllen die bestbewerteten Spiele. Darunter das Lieblingsspiel groß, Screenshot-Showcase, „Meine Liste“ mit allen Spielen, neueste zuerst, und Suchleiste (zugeklappt, öffnet per Tipp auf die Überschrift) mit Achievement-Fortschritt. Die eigene Spielebibliothek mit Filtern gibt es nicht mehr; daneben die Zahlen. Abzeichen und die Mitspieler-Liste gibt es nicht mehr. Unter der Spielerübersicht stehen die Top-Spiele der Gruppe und die neueste Aktivität. Jeder Spieler trägt seine Spiele ein: Cover-Bild, Plattform (bis zu 4), Spielart (Story/Einzelspieler, Online-Multiplayer, Koop, lokal zusammen), Genres (bis zu 4, z. B. Action, Rollenspiel, Soulslike, Rennspiel), Altersfreigabe (FSK/USK 0, 6, 12, 16, 18, als farbiges Schild auf dem Cover), Status (durchgespielt, am Spielen, abgebrochen, endlos), Achievements (alle, ein paar mit „x von y“, keine, gibt es nicht), Spielzeit (auch als „5.000+“, wenn man es nicht genau weiß), Fazit und eine Gesamtbewertung von 0 bis 10. Dazu optional Einzelwertungen für Gameplay, Grafik, Sounddesign, Story, Atmosphäre und Spielspaß. Tippt man auf die Bewertung, klappen die Einzelwertungen als Balken auf. Beim Spiel selbst kann der Spieler bis zu 12 Screenshots (Großansicht mit Blättern) und bis zu 4 Clips hinzufügen: entweder als Link (YouTube, Twitch und Streamable spielen direkt auf der Seite) oder hochgeladen (höchstens 60 Sekunden; größere Clips werden im Browser verkleinert und in Teilen gespeichert, sie laden erst beim Abspielen). Im Profil kann man nach Status und Genre filtern, oben steht das Lieblingsgenre. Jeder kann alle Profile ansehen; eintragen, ändern und löschen kann nur der Spieler selbst auf seinem Gerät, auch der Spielleiter nicht die Spiele anderer. Die Datenbank-Regeln prüfen dafür den geheimen Schlüssel des Spielers; einen vorhandenen Schlüssel kann auch der Spielleiter nicht austauschen. Dafür braucht es die neuen Datenbank-Regeln (Abschnitt `vg` in firestore.rules).
- **Spieler / Top Spiele:** Oben im Tab „Spieler“ wechselt ein Knopf zwischen der Spielerliste und „Top Spiele“ (die Top 10 jedes Spielers, `D.spView`). Die Spielerzahl steht dort nicht mehr.
- **Lieblingssong:** Unter dem Lieblingsspiel trägt jeder Spieler einen Song ein (Song, Künstler, Cover per Wikipedia-Suche oder eigenem Bild, quadratisch). Gespeichert in `songs/{Spieler}`, schreiben darf nur der Spieler selbst (wie bei den Spielen, `vgCommit`). Das Lieblingsspiel lässt sich über „✎ Auswählen“ direkt wählen (Suchleiste und Liste wie bei „Meine Liste“), es kommt auf Platz 1 der Top 10.
- **Raum-Highscore:** Jeder der 3 Räume hat seinen eigenen Highscore. Am Ende jedes Spiels trägt das Host-Gerät die Punkte automatisch ein (Quiz: die Quizpunkte, Malen und Golf: 3, 2 und 1 Punkt für die Plätze 1 bis 3). In der Raum-Leiste öffnet „🏆 Highscore“ die Liste; du als Spielleiter kannst sie zurücksetzen. Der Highscore im Tab Turnier gehört nur zum Turnier, Spiele schreiben dort nichts mehr hinein.
- **Kartenwahn:** Das klassische Ablegespiel (Regeln wie beim bekannten Kartenspiel, eigenes Design im Pixel-Look der Seite) als viertes Spiel in den Räumen, für 2 bis 8 Spieler. 108 Karten in Rot, Gelb, Grün und Blau mit Aussetzen, Richtungswechsel, +2, Farbwahl und Farbwahl +4. Wer nur noch 2 Karten hat, drückt „Letzte Karte!“, sonst können die anderen „Erwischt!“ drücken (2 Karten ziehen). Der Host stellt Startkarten (5, 7, 10), Zeit pro Zug (15, 30, 60 Sekunden oder ohne) und zwei Hausregeln ein: +2/+4 stapeln und ziehen, bis eine Karte passt. Läuft die Zeit ab, zieht das Spiel automatisch. Der Spieltisch füllt den ganzen Bildschirm, am Handy mit Karten zum Antippen und kompakten Gegner-Kacheln. Das Host-Gerät prüft jeden Zug, verlässt jemand den Raum, gehen seine Karten zurück in den Stapel. Am Ende bekommen Platz 1 bis 3 automatisch 3, 2 und 1 Punkt im Raum-Highscore. Im Querformat (Handy quer, PC) stehen die Gegner links, der Tisch in der Mitte und Status, Farbe und Knöpfe rechts, die Hand unten. Karten fliegen beim Austeilen, Legen und Ziehen im Bogen über den Tisch und drehen sich dabei um. „Letzte Karte!“ muss man spätestens 3 Sekunden nach dem Legen der vorletzten Karte drücken, sonst zieht man automatisch 2 Karten.
- **Bots:** Der Host holt in der Raum-Leiste mit „🤖 Bot dazu“ Computer-Mitspieler dazu (Leicht, Mittel oder Schwer), solange gerade kein Spiel läuft. Bots belegen einen Platz im Raum (zusammen höchstens 8) und spielen Kartenwahn (mit Strategie, rufen „Letzte Karte!“ und erwischen Vergessliche), Golf (mit derselben Physik, ihre Bälle rollen sichtbar), Quiz (Trefferquote je nach Stufe) und raten beim Malen mit (malen selbst nicht). Gesteuert werden sie vom Gerät des Hosts. Punkte im Raum-Highscore bekommen Bots nicht. So kann man jedes Spiel auch allein testen, am Handy wie am PC. Geht der letzte Mensch, verschwinden auch die Bots.
- **Golf:** Minigolf in 3D als drittes Spiel in den Räumen. Gespielt wird von unten nach oben, die Kamera folgt dem Ball (er bleibt knapp unter der Bildmitte, damit man genug Platz zum Ziehen hat); am Anfang jeder Bahn fliegt sie einmal vom Loch zum Abschlag, und oben rechts zeigt eine kleine Karte die ganze Bahn. 30 Bahnen, überarbeitet im Stil von Golf It (Weltraum-Hintergrund mit Sternen wie vorher, Holzbanden, rot-weiße Bumper, Windmühlen mit Turm und Segeln, gelb-schwarz markierte Löcher im Boden): die ersten kurz und leicht, danach länger (bis etwa 280 m) mit Kurven, Blöcken, Bumpern, Sand, Hängen, Windmühlen, Schiebeblöcken, ab Bahn 21 Löcher im Boden und Drehscheiben. Einfacher gemacht: breitere Wege, größeres Loch, weicherer Sand (bremst seit Dezember 5 % stärker), Mühlen/Scheiben/Schiebeblöcke langsam, Löcher im Boden nur am Rand und nie direkt bei einer Mühle, Wasser nur noch auf Bahn 14, kein Strafschlag mehr (Wasser oder Loch im Boden = zurück zur Stelle vor dem Schlag). Hindernisse so gestellt, dass man nicht einfach daran vorbeischlagen kann (Sand mitten im Weg, Bumper- und Flipper-Reihen versetzt bis an die Bande, Teiche zwingen zum Zickzack, Krater im Sternenfeld versetzt), Windmühlen-Flügel etwas länger, Hänge/Beschleuniger 60 % stärker. Bahn 2 ist ein U (hoch, rechts, runter), Bahn 3 hat einen Block direkt vor dem Loch, Bahn 11 Wüste ist ganz aus Sand mit 3 Löchern und einer Wand vor dem Loch. Bahn 12–30 neu gebaut, jede mit einer Idee: S-Kurve (Ecken abkürzen = Sand, Mühle in der Mitte, Bunker vor dem Loch), Uhrwerk (3 Mühlen, Timing, kleine Wandstücke am Rand dazwischen), Teiche, Schiebetür, Pendelblöcke (9 Stück, fegen über die ganze Breite), Vulkan (zwei versetzte Krater-Engpässe, Loch auf dem Gipfel mit steilen Hängen und Lava-Löchern daneben), Labyrinth (schmal, 4 Wände mit engen Lücken, Bots folgen `bp`), Insel (vorne lange Windmühle zwischen zwei Wandstücken, man muss durch; Loch hinter einem Graben, nur seitlich erreichbar), Achterbahn (rauf: Hang bremst, runter: Booster durch die Mühle in die Kurve, wieder rauf, Wächter vor dem Loch), Abgrund (Schluchten, Brücke wechselt die Seite, vor dem Loch noch eine Schlucht und Krater), Karussell (Scheiben über die ganze Breite), Schleuder (Scheiben in den Kurven), Turbo (Gegenwind-Bänder, Loch in jeder Wand-Lücke, zwei Wächter vor dem Ziel), Brücken (breite oder schmale Brücke, Wächter), Zahnräder (gegenläufige Scheiben-Paare ziehen den Ball durch), Sternenfeld (32 versetzte Krater), Schlangengrube (Zickzack mit 49 Bumpern, Reihen abwechselnd zu 3 und 4 versetzt, so dass keine gerade Linie durchgeht, Par 13), Sturm (jede Mechanik einmal: Mühle, Sand, Wasser, Bumper, Booster, Brücke, Zahnräder, Tür, Seitenwind, Plinko, Wächter, Hang, Insel), Finale (Seitenwind schiebt zu Löchern, Tür-Wände mit Schiebeblöcken, Steinblöcke im Wind, Wächter am Start). Vor dem Loch ist auf keiner Bahn ab 12 mehr freie Schussbahn (Bumper-Dreieck, Teich, Tür, Block, Wand, Scheibe, Slalom, Mühle, Krater oder Wächter). Der eigene Ball leuchtet leicht am Rand, solange man schießen kann (`gBall(..., glow)`). Bots: `gBotLeft` zählt nur Abschnitte, in deren Gang der Ball liegt (sonst sahen sie bei Zickzack-Bahnen einen Weg durch die Wand). Geprüft mit einer Simulation, die wie ein ungenauer Mensch spielt (Werkzeug in der Sitzung: golfsim/sim.js): jede Bahn im Schnitt etwa bei Par, niemand erreicht das Schlag-Maximum. Zielen mit Maus oder Finger: aufs Feld drücken, nach hinten ziehen, loslassen. Alle spielen gleichzeitig und sehen die Bälle der anderen rollen. Wer eingelocht hat, schaut den anderen zu und kann rechts unter der Punktetafel mit ◀ ▶ (oder per Klick auf einen Namen) wechseln. Sind alle eingelocht, läuft ein 3-Sekunden-Countdown bis zur nächsten Bahn. Der Host wählt alle 30 Bahnen, Leicht (1–10), Mittel (11–20), Extrem (21–30) oder eine schnelle Runde mit 6 zufälligen Bahnen, und kann ohne Wartende weiter oder beenden. Wenigste Schläge gewinnen, höchstens Par + 6 pro Bahn; die Plätze 1 bis 3 bekommen automatisch 3, 2 und 1 Punkt im Raum-Highscore.
- **Eigenen Spieler ändern:** Wer seinen Spieler selbst erstellt hat, kann ihn im Tab Spieler jederzeit bearbeiten (Foto, Name, Farbe, Schrift, Spruch), und zwar auf dem Gerät, mit dem er ihn erstellt hat. Dafür bekommt jeder Spieler beim Erstellen einen geheimen Schlüssel, den nur dieses Gerät kennt; die Datenbank-Regeln lassen Änderungen nur damit zu. Turniersiege kann nur der Spielleiter ändern, und der Spielleiter kann weiterhin alle Spieler bearbeiten. Ältere Gast-Spieler ohne Schlüssel bekommen beim ersten Bearbeiten einen, auf dem Gerät, das gerade als dieser Spieler eingestellt ist.
- **Spieler gestalten:** Foto zuschneiden (ziehen und zoomen), Schriftart, Farbverlauf, Rahmen und ein kurzer Spruch. Das geht auch für Gäste, die ihren Spieler selbst anlegen.
- **Hintergrundmusik:** Die Seite erzeugt selbst leichte Musik (Chill, Arcade, Weltraum). Jeder stellt sie über den ♪-Knopf unten rechts lauter, leiser oder stumm. Unter Optionen legst du fest, ob sie bei Gästen standardmäßig an ist.
- **Eigene Bilder** (Optionen): fliegen auf Wunsch dezent über die ganze Seite.
- **Wartebildschirm** (mit Laufschrift und fliegenden Bildern): ist vorerst ausgeschaltet, der Code ist noch da. Zum Wiedereinschalten in `index.html` `const LOBBY = false;` auf `true` setzen.
- **Quiz-Musik** wird nur auf dem Gerät gespeichert, auf dem du sie auswählst. Nimm das Gerät, das an den Lautsprechern hängt.
- **Kosten:** Der kostenlose Firebase-Tarif (Spark) reicht für so ein Turnier locker aus.
- **Abmelden** als Spielleiter: ganz unten auf der Seite.
- Daten aus der alten Claude-Version werden nicht automatisch übernommen. Spieler und eigene Quizfragen trägst du einmal neu ein.

## Turnier-Vorschau (Wartebildschirm)

Solange kein Turnier läuft (Status nicht „Läuft gerade“ und kein Turnier heute), zeigt der Tab „Turnier“ allen den **Wartebildschirm im TV-Look** („Gleich geht’s los!“ mit Scheinwerfern, „Live in Kürze“, Uhr, Laufschrift und fliegenden Bildern aus den Optionen), mit Termin und Countdown, wenn einer eingetragen ist. Highscore, Zufallsrad und Spieleliste sind so lange nicht erreichbar. Der Spielleiter sieht denselben Bildschirm mit **„Turnier bearbeiten“** (alles einrichten, die Spieler sehen weiter den Wartebildschirm) und **„Jetzt für alle starten“**.
Wechselt der Admin im Bearbeitungsmodus („✏️ Turnier bearbeiten“) in die Spieler-Ansicht, bleibt der Modus offen: Er sieht Highscore, Zufallsrad und Spieleliste dann so, wie die Spieler sie später sehen, ohne Admin-Knöpfe. Zurück in der Admin-Ansicht ist er wieder im Bearbeitungsmodus (`tourLocked` prüft dafür `S.realAdmin`).

Ganz oben in **Optionen** gibt es die Karte **„🏆 Turnier“** mit vier Stufen:
- **Kein Turnier geplant:** Wartebildschirm „Aktuell kein Turnier“, Laufschrift „Aktuell ist kein Turnier geplant“ (Standard).
- **Bald (noch ohne Termin):** „Gleich geht’s los!“ und „Live in Kürze“, ohne Countdown.
- **Termin mit Countdown:** Datum und Uhrzeit; überall läuft ein Countdown bis zum Start.
- **Läuft gerade:** Turnier-Tab für alle offen.

„Wartebildschirm ansehen“ zeigt dem Spielleiter den Bildschirm so, wie ihn die Spieler sehen. Die Laufschrift-Meldung „Heute im Studio“ gibt es nicht mehr.

## Zuschauen und Mitspieler flüssig zeigen (gilt für alle Spiele mit Bewegung)

Andere Geräte schicken ihren Stand nur alle 0,7 bis 1,4 Sekunden (Firestore-Grenzen). Deshalb gilt für jedes Spiel, auch für neue:
- Mitspieler werden aus Stand + Geschwindigkeit **vorhergesagt** und gleiten weich dorthin (`netFollow` für Laufen/Lizenz, eigene Vorhersage bei Flug und Rennen, Nachrechnen der Physik bei Golf, Bowling und Snake).
- **Zuschauer-Kameras folgen immer diesem vorhergesagten Ghost**, nie dem rohen Stand `M.p`. Vorher stand die Kamera beim Flug-Zuschauen still und sprang alle 1,4 s um bis zu 77 m, jetzt fährt sie gleichmäßig mit.
- Wer ein neues Spiel mit Bewegung baut: Geschwindigkeit (`vx`, `vz`) mitschicken und `netFollow` nutzen.

## Kniffel

Raum-Spiel für 1 bis 8 Spieler (auch mit Bots), unter „Für mehrere Spieler“. Jeder Zug: bis zu 3-mal würfeln, Würfel durch Antippen halten, dann ein freies Feld auf dem Block eintragen. 13 Felder: Einser bis Sechser (ab 63 oben +35 Bonus), Dreierpasch, Viererpasch, Full House 25, Kleine Straße 30, Große Straße 40, Kniffel 50, Chance. Zeit pro Zug 30/60/90 s oder ohne, läuft sie ab, wird das beste freie Feld eingetragen. Der Host wählt 1, 3 oder 5 Runden: Eine Runde ist ein ganzer Block mit 13 Würfen, danach beginnt ein neuer Block (ein anderer Spieler fängt an), und am Ende zählt die Summe aller Runden (`s.gn`, `s.g`, `s.past`, `knRoundEnd`).

**Würfelbecher:** „Würfeln“ gedrückt halten schüttelt einen Becher über den Würfeln (Klappern, Vibration am Handy), Loslassen knallt ihn umgedreht auf den Tisch (Rumms), dann wird gewürfelt und der Becher hebt sich. Kurz tippen oder Enter macht dasselbe in schnell (`knCupStart`/`knCupRelease`, Overlay außerhalb von `render`). Die Bewegungen laufen über Web Animations (`el.animate`), damit sie auch bei „Animationen reduzieren“ am Handy zu sehen sind. Zum Eintragen wählt man zuerst die Würfel aus, die zählen sollen (dieselbe Auswahl wie zum Halten), erst dann lassen sich die Felder antippen; es zählen nur die ausgewählten Würfel (`req.m`). Bots und abgelaufene Zeit nehmen alle 5. Solange der Würfeln-Knopf gedrückt ist, vibriert das Handy durchgehend. Die Würfel liegen auf einem grünen Spielbrett kreuz und quer mit Drehung (`knLayout`, Zufall aus `s.seq`, damit alle dasselbe sehen). Gehaltene Würfel bleiben liegen, wo sie waren, die neuen purzeln aus der Brett-Mitte an ihren Platz. Unter dem Würfeln-Knopf steht kein Hilfetext mehr, nur bei anderen „X ist dran …“. Würfelt jemand anderes oder ein Bot, sehen alle denselben Becher (kurz schütteln, aufknallen, anheben; `knCupAuto`). Jeder Spieler hat seine eigene Brettfarbe (`KN_FELT` nach Reihenfolge), und beim Zugwechsel erscheint kurz „X ist dran“ bzw. „Du bist dran!“ über dem Brett (`knTurnBanner`). Bots warten, bis Becher und Hinweis weg sind. Die Bewegungen laufen über Web Animations (`el.animate`), damit sie auch bei „Animationen reduzieren“ am Handy zu sehen sind: Einfliegen, Schütteln mit hüpfenden Würfeln oben im Becher, Ausholen und Umdrehen, Aufprall mit Staub und wackelndem Tisch, Becher kippt weg, Würfel purzeln heraus. Zum Eintragen wählt man zuerst die Würfel aus, die zählen sollen (dieselbe Auswahl wie zum Halten), erst dann lassen sich die Felder antippen; es zählen nur die ausgewählten Würfel (`req.m`). Bots und abgelaufene Zeit nehmen alle 5. Solange der Würfeln-Knopf gedrückt ist, vibriert das Handy durchgehend. Die Würfel liegen auf einem grünen Spielbrett kreuz und quer mit Drehung (`knLayout`, Zufall aus `s.seq`, damit alle dasselbe sehen). Gehaltene Würfel bleiben liegen, wo sie waren, die neuen purzeln aus der Brett-Mitte an ihren Platz. Unter dem Würfeln-Knopf steht kein Hilfetext mehr, nur bei anderen „X ist dran …“. Würfelt jemand anderes oder ein Bot, sehen alle denselben Becher (kurz schütteln, aufknallen, anheben; `knCupAuto`). Jeder Spieler hat seine eigene Brettfarbe (`KN_FELT` nach Reihenfolge), und beim Zugwechsel erscheint kurz „X ist dran“ bzw. „Du bist dran!“ über dem Brett (`knTurnBanner`). Bots warten, bis Becher und Hinweis weg sind.

Technik wie Uncle Grandpa: gespeichert im Raum-Feld `uno` mit `g:'kn'`, nur das Host-Gerät schreibt den Stand (`knApply`), die anderen schicken Wünsche in `uno.r`. Gehaltene Würfel bleiben bis zum Wurf auf dem eigenen Gerät und gehen mit dem Wurf mit (`h`). Bots halten die häufigste Augenzahl oder eine Straße und nehmen das beste Feld (`knBestCat`). Highscore: Platz 1 bis 3 bekommen 3/2/1 Punkte, im Turnier 10/6/3/1.

## Uncle Grandpa ärgere dich

**Große Karte für bis zu 8 Spieler** (Host wählt „🌟 Groß · bis 8 Spieler“, `cfg.big`, im Spielstand `s.n = 8`): Sternbrett mit 8 Armen in 8 Farben (Gelb, Grün, Rot, Blau, Pink, Lila, Orange, Weiß), 6 Felder pro Spieler (48 in der Runde, `MAD8`, `madSeg`, `madT`), Ziel mit 4 Feldern vom eigenen Arm zur Mitte. Geht auch zu dritt oder viert; die Farben werden gleichmäßig verteilt. Regeln wie sonst.

Brettspiel für 2 bis 4 Spieler in den Spiele-Räumen (Regeln wie beim bekannten Klassiker: mit 6 raus, nach 6 nochmal, Startfeld räumen, rauswerfen, exakt ins Ziel). Host-Einstellungen: Zeit pro Zug, Schnellstart, Schlagzwang. Bots spielen mit (leicht, mittel, schwer). Platz 1 bis 3 bekommen 3, 2 und 1 Punkt im Raum-Highscore. Der Spielstand liegt im Raum-Feld `uno` mit `g:'mad'`, deshalb braucht es keine neuen Firebase-Regeln.

## Blackjack

Raum-Spiel für 1 bis 8 Spieler gegen die Bank (das Gerät des Hosts ist die Bank). Start-Chips einstellbar (500 bis 10.000, Standard 2000), 5, 10 oder 20 Runden. Karte, Bleiben, Verdoppeln, Teilen (einmal, geteilte Asse bekommen eine Karte). Bank zieht bis 16, bleibt ab 17. Blackjack zahlt 3:2. Bots spielen mit (schwer = Grundstrategie). Platz 1 bis 3 nach Chips bekommen ab 2 Spielern 3, 2 und 1 Punkt. Spielstand im Raum-Feld `uno` mit `g:'bj'`.

## Dicktris

Fallende-Blöcke-Spiel im Raum: alle spielen gleichzeitig auf ihrem eigenen Feld (PC: Pfeiltasten, Leertaste, C; Handy: Wischen und Knöpfe). Modi Battle (ab 2 Reihen bekommen die anderen Müllzeilen) und Klassisch, Dauer 2/3/5 Minuten oder bis alle raus sind, Start-Level einstellbar. Mini-Felder der anderen live. Jeder schreibt nur `uno.p.<Spieler>` (alle 2 Sekunden und bei Reihen/Raus). Platz 1 bis 3 nach Punkten ab 2 Spielern in den Raum-Highscore.

## Designs

In **Optionen → 🎨 Design** wählt der Spielleiter das Design der Webseite für alle: **Arcade (Pixel)** oder **Neon-Glas** (Standard). Neues Design: Eintrag in `DESIGNS` (index.html) und ein CSS-Block mit `html[data-design="id"]`.

## Turnier-Check-in

Sobald das Turnier läuft („Läuft gerade“ oder Termin erreicht), sehen alle im Turnier-Tab zuerst den Check-in: „✅ Ich bin dabei!“ und eine Liste, wer schon da ist und wer noch fehlt. Der Spielleiter bestätigt mit „✅ Alle da: Turnier starten“ (speichert `settings.chk`). Danach sieht jeder einmal die Übersicht mit den Spielen aus dem Zufallsrad und dem Preisgeld pro Platz, dann ist das Turnier offen. Check-ins liegen als `presence/chk_<Turnier>_<Spieler>`, deshalb braucht es keine neuen Firebase-Regeln.

## Private Räume

Der Host kann seinen Raum in der Raum-Leiste mit **„🔓 Öffentlich“ / „🔒 Privat“** umschalten. Bei „Privat“ lädt er über **„💌 Einladen“** Spieler ein (wer schon im Raum ist, ist automatisch eingeladen). Alle anderen sehen den Raum mit 🔒 und können weder beitreten noch zuschauen; Eingeladene sehen „Du bist eingeladen“. Wer rausgeworfen wird, verliert seine Einladung. Verlässt der Letzte den Raum oder ist der Host 10 Minuten weg, ist der Raum wieder offen. Die Firestore-Regeln prüfen das ebenfalls (nach dem Veröffentlichen der Regeln).

## Spielmodus und Teams
Unter Optionen → 👥 Spielmodus stellt der Spielleiter ein: Alle gegen alle, Duos, Trios oder Squads (4er).
Im Team-Modus werden die Teams ausgelost (unter allen, die beim Check-in dabei sind) und können danach per Tippen
getauscht, verschoben und umbenannt werden. Highscore, Siegertreppchen und Preisgeld gelten dann pro Team.
Teams stehen in `meta/settings` (`fmt`, `teams`), Team-Punkte als Punkte-Einträge mit `playerId: "T:<teamId>"`.

Ins Zufallsrad können auch die Server-Spiele (Quiz, Minigolf, Blackjack usw.) aufgenommen werden. Jedes Spiel im Rad
ist im Team-Modus als „Team“ oder „Solo“ markiert. Punkte vergibt der Spielleiter wie gewohnt mit +/−.

## Turnier-Lobby
Zieht das Zufallsrad im laufenden Turnier ein Server-Spiel, legt der Admin automatisch die eigene Turnier-Lobby `rt` an
(zusätzlich zu Raum 1 bis 3, angezeigt als „🏆 Turnier-Lobby“). Sie ist immer privat, eingeladen sind nur die Check-in-Spieler,
der Admin ist Host. In der Raumliste sehen sie nur die Eingeladenen und der Admin. `settings.tgo = {id, room, kind, go}`:
Erst wenn der Admin am Rad auf „🏆 Alle rüber“ klickt, wird `go` gesetzt und alle Turnier-Spieler wechseln gleichzeitig.
Nochmal klicken holt Nachzügler. Die Firestore-Regel erlaubt `rt` nur dem Admin zum Anlegen und hält sie privat.
Ist die neue Regel noch nicht veröffentlicht, nimmt der Admin wie früher einen freien Raum 1 bis 3.
Bei Tischtennis/Air-Hockey wählt der Host dort 2 Spieler aus, die anderen schauen zu. „Turnier stoppen“ leert die Lobby.



**Runden pro Spiel:** Nimmt der Admin im Turnier-Tab ein Server-Spiel ins Zufallsrad, fragt die Seite „Wie viele Runden?“ (1 bis 5, `settings.trd`). Im Rad steht danach z. B. „3 Runden“ am Spiel. Zum Ändern das Spiel abwählen und neu hinzufügen. Ist eine Runde in der Turnier-Lobby fertig, startet das Gerät des Admins (Host) das Spiel nach 12 Sekunden automatisch neu (`tourRepeatTick`, gezählt in `tgo.rd`/`tgo.last`). Oben im Spiel steht „Runde x von y“. Nach der letzten Runde geht es am Zufallsrad weiter. Turnierpunkte gibt es für jede Runde.
## User-ID (Handy und PC)
Jeder Spieler hat eine User-ID (16 Zeichen, z. B. `K7QD-M2XA-9PRT-HW4C`). Am Spieler steht nur ihr SHA-256 (`kh`), die ID selbst in
`rooms/{raum}/pk/{spieler}` – lesen darf das nur der Admin. Wer etwas Geschütztes ändert (Profil, Videogames, Tickets), schreibt im selben
Vorgang `pk` mit `t = Serverzeit`; die Regel prüft, dass der Hash der ID zu `kh` passt (`pkOk`). Die ID wechselt dabei nicht, deshalb
klappt es auf mehreren Geräten. Im eigenen Profil sieht man die eigene ID (Zeigen/Kopieren), auf einem anderen Gerät gibt man sie ein
(„Mit deiner User-ID verbinden“, auch unter Spieler ohne eigenen Spieler). Admin: Optionen → User-IDs zeigt alle, „Neu vergeben“ macht die
alte ungültig. Alte Geräte-Schlüssel (48 Hex-Zeichen, wechselten bei jedem Speichern) werden beim nächsten Speichern zu einer User-ID.
## Klick-Sounds
Leise Bestätigungstöne für Knöpfe, Reiter und Auswahl-Chips (eigene Töne für Reiter, An/Aus, Hauptknöpfe und Schließen).
Während eines laufenden Spiels bleiben sie still. Pro Gerät abschaltbar unter Optionen → Musik und Sounds (`turnier-uisnd`).

## Bowling
🎳 Bowling für alle im Raum (auch Bots), 3, 5 oder 10 Frames, echte Bowling-Wertung mit Strike, Spare und Extrawurf im letzten Frame.
Werfen wie beim Minigolf: Kugel nach unten ziehen und loslassen (Länge = Kraft, schräg = Richtung), Effet per Auswahl unter der Bahn. Wer dran ist, rechnet den Wurf
mit fester Physik durch und schreibt Wurf + Ergebnis + neuen Stand auf einmal (`uno` mit `g:'bw'`); alle spielen ihn als Animation ab.
Frames werden als Map gespeichert (`{"0":[…]}`), weil Firestore keine Listen in Listen erlaubt. Nach 45 s ohne Wurf wirft der Host automatisch.
Physik: Die Kugel rutscht vorne auf dem Öl fast gerade und hakt hinten auf trockenem Holz (Effet), dabei wird sie etwas langsamer.
Pins kippen in Stoßrichtung um und sind beim Kippen/Liegen ein Stab, der Nachbarn mitreißt; harte Treffer lassen sie springen und drehen,
an den Seitenwänden prallen sie zurück, leichte Stöße lassen sie nur wackeln. Alles in festen Schritten, damit alle Geräte dasselbe sehen.


## Schach
Raumspiel `ch` (im Feld `uno`, g:'ch'), 1 gegen 1 wie Tischtennis/Air-Hockey: Sind mehr im Raum, wählt der Host 2 aus, der Rest schaut zu.
Farben werden ausgelost, Revanche tauscht sie. Brett als 64-Zeichen-Text (`b`), Züge als „e2e4“ (`h`), Uhr optional (3/5/10/15 Min, `tl`/`at`).
Alle Regeln (Rochade, en passant, Umwandlung mit Auswahl, Matt, Patt, 50 Züge, dreifache Wiederholung, zu wenig Material,
Aufgeben, Remis anbieten). Die Zuggenerierung ist mit Perft-Stellungen geprüft. Bot (Host): Alpha-Beta mit Feldtabellen,
leicht/mittel/schwer = Tiefe 1/2/3, höchstens 0,8 s pro Zug. Highscore: Sieg +3, Niederlage +1, Remis je +2.

## Wer wird der nächste ApoRed?
Raumspiel `ap` (Feld `uno`, g:'ap'), alle im Raum spielen gleichzeitig dieselben 30 Fragen (aus `BANK`, Kategorien Games/Geschichte/
Wissen/Filme/Serien/Anime; 6 Stufen zu je 5 Fragen: sehr leicht, leicht, mittel, schwer, sehr schwer, Profi). Dazu kommen 180 eigene ApoRed-Fragen in `AP_QB` (30 pro Stufe, Schlüssel `9.<Stufe>.<Nr>`); in der Profi-Stufe sind 3 von 5 Fragen aus `AP_QB[5]`. Das startende Gerät merkt sich gespielte Fragen (`localStorage.apSeen`) und nimmt erst ungespielte. Geldleiter 25 € bis 1 Mio, Sicherheitsstufen 1.000 € (Frage 10) und 32.000 € (Frage 20),
**Schwierigkeit pro Frage** (`AP_RATE`, `apRate`): Alle rund 2.400 Fragen, die ApoRed nutzt, sind einzeln von 0 (sehr leicht) bis 5 (Profi) bewertet, wie die Treppe bei „Wer wird Millionär“. Die Quiz-Stufen gelten nur innerhalb eines Themas (eine „sehr schwere“ One-Piece-Frage ist für Fans leicht), deshalb zieht ApoRed jede Stufe aus dieser eigenen Bewertung. Neue Fragen ohne Bewertung nehmen ihre Quiz-Stufe.
Normale Runden: Der Host wählt „Normal · 1 Fehler = raus“ oder „2 Leben wie im Turnier“ (`uno.lives`, Herzen neben der Frage). Mit 2 Leben geht es nach Fehler 1 und 2 mit der nächsten Frage weiter, Aussteigen und Gewinnstufen bleiben wie normal.
Im Turnier (Lobby mit `tour`, Feld `uno.tour`): Punkte = Nummer der Frage, bei der man rausfliegt (alle 30 = 30), 2 Leben (`pr.mx` zählt Fehler, nach Fehler 1 und 2 geht es mit der nächsten Frage weiter), kein Aussteigen, der Stand der anderen ist bis zum Ende verborgen; die Punkte gehen direkt in den Lobby-Highscore. Bestätigen per Doppelklick/doppelt tippen auf die Antwort, Aussteigen nur auf den Sicherheitsstufen (Frage 10 und 20), Joker 50:50 / Publikum / Telefon (fest aus der Frage berechnet). Beim Telefon-Joker werden 2 von 10 Personen ausgelost, man ruft eine davon an; Name und Bild der 10 Personen stellt der Spielleiter unter Optionen → Spiele ein (`rooms/{room}/media/ap_phone`). Mit 10 % taucht als dritte Person der Witz-Anrufer „ApoRed“ auf (höchstens einmal pro Spiel und Spieler); er zeigt Text oder ein MP4 (`media/ap_vid`, bis 10 MB), währenddessen steht die Zeit, danach geht es mit den 2 normalen Personen weiter. Optional 30 oder 60 s pro Frage. Nach einer richtigen Antwort bleibt „✓ Richtig!“ 3,5 Sekunden stehen, dann kommt die nächste Frage. Wer raus ist (oder fertig), schaut automatisch den anderen zu und kann oben wählen, wem.
Jeder schreibt nur `uno.pr.<id>` = {lv, st, at, jf/jp/jt}; die anderen sehen nur Stufe und Status, nie die Frage. Bots spielt der Host.
Highscore nach Gewinn: 1. +3, 2. +2, alle weiteren mit Gewinn +1.
Musik: Der Admin lädt unter Optionen → Musik eine MP3 (bis 8 MB) hoch. Sie liegt Base64 in Stücken in `rooms/{raum}/media`
(`apored` = Infos, `apored_0…` = Daten), jedes Gerät lädt sie einmal und speichert sie in IndexedDB. Läuft bei allen, solange das Spiel läuft;
🔊/🔇 oben im Spiel schaltet sie pro Gerät stumm.

## Air-Hockey und 2er-Spiele
🏒 Air-Hockey: 1 gegen 1 (auch gegen einen Bot), bis 5, 7 oder 10 Tore. Gespeichert im Raum-Feld `uno` mit `g:'ah'`.
Der Puck läuft auf jedem Gerät mit festen Rechenschritten gleich weiter. Treffer und Tore auf einer Hälfte schreibt nur deren
Besitzer (bei Bots der Host) als neues Puck-Ereignis. Tischtennis und Air-Hockey sind 2er-Spiele: Sind mehr als 2 im Raum, wählt der Host aus,
wer gegeneinander spielt; die anderen schauen zu.

## Pause in Raum-Spielen
In jedem laufenden Raum-Spiel gibt es rechts unten einen Pause-Knopf (für alle Mitspieler). Die Pause steht im Spiel-Objekt
als `pz = {at, by, auto}`. Während der Pause laufen keine Zeiten, Host-Abläufe oder Bots; beim Weiterspielen werden die
gespeicherten Zeitpunkte und die Zähler auf jedem Gerät um die Pausenlänge verschoben.
Spielt man allein (nur Bots oder Solo), pausiert das Spiel automatisch, sobald man die Seite verlässt (z. B. für WhatsApp).

## Tischtennis
Raum-Spiel 🏓 für 1 gegen 1 (auch gegen einen Bot), bis 5, 11 oder 21 Punkte. Gespeichert im Raum-Feld `uno` mit `g:'tt'`.
Jeder Schlag ist ein einziger Schreibvorgang. Der Ball startet auf jedem Gerät, sobald es den Schlag sieht; ob er zurückkommt,
entscheidet das Gerät des Annehmenden (bei Bots der Host). Sieger +3, Verlierer +1 im Raum-Highscore.

## Geburtstage
Jedes neue Konto muss seinen Geburtstag (Tag, Monat, Jahr) angeben; bestehende Spieler werden beim nächsten Besuch einmal danach gefragt.
Hat jemand Geburtstag (deutsche Zeit, 29.2. in normalen Jahren am 28.2.), feiert die Seite dezent mit: schmales Banner unter der Leiste, ein paar blasse Ballons und etwas Konfetti im Hintergrund. In den Spielen (alle Raum-Ansichten, `roomTabs`) wird nichts davon angezeigt.
Weil die Firestore-Regeln kein eigenes Feld erlauben, hängt das Datum hinten an `shape` (z. B. `oval~20000314`).
Vorschau für den Spielleiter: Optionen → Aussehen → 🎂 Geburtstage.

## Rauswurf bei Inaktivität
Wer in einer Lobby eine bestimmte Zeit nichts tut (kein Tippen, Klicken, keine Taste), verlässt sie automatisch. Ausnahme: In der Admin-Lobby und in Turnier-Lobbys (`L.tour`) fliegt niemand raus.
Eine Minute vorher kommt „Bist du noch da?“. Die Zeit (1–30 Minuten, Standard 30) stellt der Spielleiter unter
Optionen → ⏱️ Rauswurf aus der Lobby ein (`meta/settings.afk`).

## Spieler-Ansicht für den Spielleiter

Unten links gibt es für den Spielleiter den Knopf **„Spieler-Ansicht“**. Damit sieht er die Seite so, wie ein normaler Spieler sie sieht (ohne Admin-Knöpfe, Support als Spieler, Sperrbildschirm vor dem Turnierstart usw.). Ein gelber Streifen oben zeigt, dass die Spieler-Ansicht an ist; „Admin-Ansicht“ schaltet zurück. Es erscheinen dabei keine Hinweis-Meldungen. Angemeldet bleibt man dabei als Spielleiter. In laufenden Spielen ist der Knopf ausgeblendet. Nach dem Neuladen ist wieder die Admin-Ansicht an.

## Support

Eigener Tab „Support“ (links neben „Optionen“). Spieler schreiben dort Tickets in einem Assistenten mit 4 Schritten:
1. **Art:** Fehler, Idee, Verbesserung, Frage oder Sonstiges.
2. **Bereich:** 16 Bereiche (z. B. Minigolf, Kartenwahn, Profile, Handy-Ansicht), dazu passende Unterpunkte, bei Minigolf die Bahn (1 bis 30) und ein freies Feld „Wo genau?“. Kommt man aus einem Spiel in den Support, ist der Bereich (und bei Minigolf die Bahn) schon vorgeschlagen.
3. **Details:** Titel und Beschreibung; bei Fehlern Schritte zum Nachstellen, „Was hätte passieren sollen?“, wie oft und wie schlimm; bei Ideen und Verbesserungen „Warum wäre das gut?“ und wie wichtig.
4. **Bilder und Absenden:** bis zu 3 Screenshots, auf Wunsch technische Infos (Gerät, System, Browser, Fenstergröße), Vorschau des Tickets.

Angefangene Tickets werden als Entwurf gespeichert. Spieler sehen „Meine Tickets“, ein Ideen-Board und bekannte Fehler, können für fremde Ideen und Fehler stimmen („Will ich auch“ / „Passiert mir auch“), eigene Tickets ergänzen oder zurückziehen. Der Spielleiter sieht alle Tickets mit Zählern, Filtern (Status, Art, Bereich), Suche und Sortierung (z. B. „Dringlichste“), setzt den Status (Neu, In Bearbeitung, Erledigt, Abgelehnt) und antwortet, auch mit Schnellantworten. Neue Antworten und neue Tickets zeigt eine Zahl am Tab.

## Dauerlink für Discord

Unter „Optionen“ kann der Spielleiter einen **Dauerlink** erstellen. Er läuft nie ab (bis 2100), bringt neue und alte Spieler ohne Passwort direkt auf den Server und zeigt nach einem Passwortwechsel automatisch auf den neuen Server. „Neuen Link erstellen“ oder „Sperren“ macht den alten Link sofort ungültig. Beim Posten in Discord erscheint eine Vorschau mit Titel und Bild (og.png).

## Noch offen (am PC erledigen)

- Die aktuelle `firestore.rules` in der Firebase-Konsole veröffentlichen (Abschnitte `vg`, `vgm`, `vgp`, die Änderung bei `players`, der Dauerlink bei `invites` und `admin/invite`, Support bei `tickets` und `tkimg`). Vorher können Spieler keine eigenen Spiele, Screenshots oder Clips eintragen, der Dauerlink lässt sich nicht erstellen, und Spieler können keine Support-Tickets schreiben.

## Quiz-Fragen

Themen in `CATS` (Index): 0 Videospiele, 1 Flaggen, 2 Geschichte, 3 Allgemeinwissen, 4 Schätzfragen, 5 Filme, 6 Serien, 7 Animes, 8 Deutschland (`GERMANY`, 5 × 30). Weitere Fragen stehen in `QUIZ_MORE` und `FLAGS_MORE` und werden hinten an `BANK` angehängt, damit alte IDs (`v3-Thema-Stufe-Nr`) gleich bleiben. Die 280 ApoRed-Fragen (`AP_QB`) kommen im Quiz mit Thema aus `AP_QB_CAT` dazu (IDs `ap-Stufe-Nr`). Jedes Thema hat pro Stufe mindestens 40 Fragen (Dezember 2026: je Thema 100 neue, bei Videospielen und Animes je 125, plus 100 neue ApoRed-Fragen; danach noch einmal je Thema und Stufe 10 neue sowie 50 ApoRed-Allgemeinwissensfragen, jetzt 330 eigene ApoRed-Fragen; neue Fragen immer hinten anhängen). Schon gestellte Fragen merkt sich das Quiz in `seen` und nimmt erst ungestellte.

## Spiele im Turnier

In der Turnier-Lobby (`lobby().tour`) zählen Punkte direkt aufs Turnier-Konto (`points`, schreibt der Admin als Host, feste IDs verhindern Doppelbuchungen, siehe `tourPay`):
- Quiz: jede richtige Antwort sofort, sehr leicht 1 bis sehr schwer 5 Punkte (`tourQuizPay`, IDs `tq_<quiz>_<runde>_<feld>`).
- ApoRed: am Ende die Nummer der Frage, bei der man rausfliegt (IDs `tap_<spiel>_<spieler>`).
- Alle anderen Spiele: am Spielende nach `TOUR_RULES`/`tourRows` (IDs `tg_<art>_<spiel>_<spieler>`): Malen Malpunkte ÷ 25, Minigolf pro Bahn 6 − Schläge (min. 0), Kartenwahn und Uncle Grandpa nach Platz 10/6/3/1, Blackjack Chips ÷ Start × 5, Dicktris 1 pro Reihe, Tischtennis und Air-Hockey 1 pro eigenem Punkt/Tor + 5 für den Sieg, Bowling Punkte ÷ 10, Schach Sieg 10 / Remis 5 / Niederlage 1, WARUM BIST DU SO GROß?! nach Platz 10/7/5/3/2/1 (ohne Apfel 0).
- Am Spielende zeigt `tourCardHTML` (über `lobbyHsHTML`) die Regel und die vergebenen Turnierpunkte.

## Codenames

- Team gegen Team ab 4 Spielern: Rot und Blau, je mindestens ein Spion 🕵️ (der Host kann auch mehrere Spione pro Team einstellen, z. B. bei 8 Leuten 2 Spione und 2 Rater pro Team; jeder Spion darf den Hinweis geben), alle anderen im Team raten. Gespeichert als s0/s1. Jedes Team braucht mindestens 2 Leute, bis 8 pro Team. Bots raten nur, wenn im Team kein Mensch rät.
- 286 Wörter in 26 Oberbegriffen (zuletzt 60 neue dazu), damit sich die Runden mehr abwechseln.

## Stadt, Land, Fluss

Raumspiel `slf` (Feld `uno`, `g:'slf'`): Kategorien `cats` (3 bis 8 aus `SLF_CATS`), Runden 3/5/8, Zeit 60–180 s oder ohne. Am Rundenanfang wird der Buchstabe 3 s lang ausgewürfelt (`SLF_ROLL`, `at` liegt dafür in der Zukunft), dann Phasen `write` → `stop` (jemand drückt STOPP oder Zeit vorbei, 3 s zum Einsammeln) → `check` (Antworten prüfen, ✗-Stimmen in `x`, abgelehnt erst wenn alle anderen Spieler ✗ drücken, `slfNeed`; dann 0 Punkte, auch fürs Turnier). Antworten pro Spieler in `pr.<pid>.r<Runde>`. Punkte (`slfCell`): als Einziger 20, eigenes Wort 10, doppelt 5. Turnier: Punkte ÷ 10.


**Prüfhilfe beim Abstimmen:** Neben jeder Antwort zeigt 📖, dass es das Wort bei Wikipedia (oder sonst im Wiktionary) gibt (antippen öffnet die Seite), ❓ heißt nicht gefunden (kann trotzdem stimmen), G öffnet eine Google-Suche. Jedes Gerät fragt selbst ohne Schlüssel bei der Wikipedia-API an (`slfWikiCheck`), nichts wird gespeichert. Google lässt sich aus der Seite heraus nicht automatisch abfragen. Rausvoten bleibt bei den Spielern.
## Weihnachten und Silvester

- Vom 1. bis 30. Dezember (deutsche Zeit) läuft die ganze Seite im Weihnachts-Look (das Banner mit Adventszeit-Countdown steht nur im Hauptmenü und im Turnier-Menü, dort direkt im „Gleich geht’s los“- bzw. Check-in-Bildschirm samt Schnee): Schneeflocken, Lichterkette, rot-grüne Akzente und ein Banner mit den Tagen bis Heiligabend.
- Am 31. Dezember und 1. Januar kommt der Silvester-Look: Feuerwerk, goldene Funken und ein Countdown bis Mitternacht, danach „Frohes neues Jahr“.
- Optionen → Aussehen → „Weihnachten und Silvester“: Vorschau-Knöpfe (nur für dich sichtbar) und für den Spielleiter ein Schalter, um es für alle abzuschalten (`meta/settings.season`).
- Mit „Bewegung reduzieren“ bleibt die Deko stehen statt zu fallen.

## Schiffe versenken

- Steht zweimal in der Spielauswahl: bei „Nur zu zweit · 1 gegen 1“ (genau 2 Spieler) und bei „Für mehrere Spieler“ als **Schiffe versenken Krieg** (jeder gegen jeden, 3 bis 7). In der Turnier-Lobby gibt es nur den Mehrspieler-Modus. Bots spielen mit.
- Jeder zieht seine 6 Schiffe (Kreuzer 4, T-Schiff 4 in T-Form, Blitz 4 im Zickzack, 2 Zerstörer 3, U-Boot 2; von oben gezeichnet) aus dem Hafen selbst aufs 12 × 12 Feld: verschieben per Ziehen, drehen per Antippen, vom Feld ziehen = zurück in den Hafen. 🔀 Zufällig gibt es als Hilfe. Schiffe dürfen direkt nebeneinander liegen, nur nicht übereinander. 90 Sekunden Zeit, danach werden fehlende Schiffe zufällig dazugelegt.
- Spielbrett 12 × 12 (A–L, 1–12). Gegner-Feld hellgrau, eigenes Feld mit grünem Rahmen.
- Ansicht: links die Spielerliste (wer dran ist, Schiffe übrig, im Krieg-Modus Ziel antippen), rechts ein großes Brett. Wer dran ist, sieht das Feld des Gegners; sonst wechselt die Ansicht auf die eigene Flotte (läuft eine Animation, wartet der Wechsel kurz). Per Hand umschaltbar. Punkte und Power-ups stehen in einer Reihe unter dem Brett.
- Power-ups: jeder normale Schuss ins Wasser = 1 ⭐. 📡 Radar (10 ⭐, 3 × 3 absuchen, zählt als ganzer Zug), 💣 Bombe (16 ⭐, 3 × 3 sprengen), ✈️ Flugschiff (20 ⭐, ganze Spalte oder Reihe). Kosten werden abgezogen, der Rest bleibt. Bots nutzen alle drei Power-ups selbst (Radar zum Suchen, Bombe auf Spuren, Flugschiff über volle Linien) und schießen danach gezielt auf Radar-Funde.
- Animationen (per JavaScript, laufen auch mit „Bewegung reduzieren“): fallende Granate mit Fadenkreuz, Wasserspritzer, Explosionen mit Funken und Rauch, Bombe mit Druckwelle, Flugschiff fliegt über die Linie, Radar-Schwenk, wackelndes Brett, Banner (Los geht's, Du bist dran, Versenkt, Sieger mit Konfetti), +1 ⭐ fliegt hoch, Wasser glitzert, Schiffe springen beim Aufstellen ein.
- Reihum schießen, immer abwechselnd (auch nach einem Treffer). 30 Sekunden pro Schuss, sonst schießt der Computer.
- **Schiffe versenken Krieg** (Mehrspieler) läuft in Runden: Es wird ausgelost, wer zuerst beschossen wird, dann schießen alle anderen gleichzeitig je einmal auf diesen Spieler (ein Radar zählt auch als dieser Zug), danach ist der Nächste das Ziel. Keiner sieht die Schüsse der anderen, versenkte Schiffe sieht jeder, Power-ups werden angesagt (ohne Ergebnis). Jeder Spieler hat eine Farbe (das Brett des Gegners hat seine Farbe), das eigene Brett ist grün. Anzeige: Spielerliste am PC fest ganz links am Bildschirm (Brett mittig), das Ziel der Runde ist orange markiert („WIRD BESCHOSSEN“, Brett pulsiert), bei den anderen steht „✓ hat geschossen“ oder „⏳ zielt noch“, oben zusätzlich als Avatar-Reihe. Felder in `uno`: ph {n, tgt, at}, done {pid: Runde}, ev {pid: [Aktionen]}; Rundenwechsel, Ausscheiden und Sieg schreibt nur der Host.
- 1 gegen 1: streng abwechselnd (kein Extraschuss nach Treffer), graue Bretter.
- Turnier ohne Power-ups (`M.tour`): keine Radar/Bombe/Flugschiff-Leiste, keine ⭐-Punkte, Bots schießen nur normal.
- Turnier: wer zuerst untergeht, bekommt 1 Punkt, jeder danach 1 mehr, der Sieger so viele wie Spieler (`svTourPts`).

## Turnier beenden

- Admin-Knopf „🏆 Turnier beenden“ im Turnier-Tab (unter Highscore/Zufallsrad) und unter Optionen → Turnier (`tour-end`). Er hält die ersten 3 der Rangliste fest (`settings.cerTop`), startet die Siegerehrung für alle (`settings.cer`), setzt alle Turnierpunkte auf 0 (`ops.clearPoints`) und stellt das Turnier auf „Kein Turnier geplant“ (`tourShutdown`, wie Stoppen, nur mit Status `none`).
- 6 Minuten nach dem Start der Siegerehrung (etwa 1 Minute Animation + 5 Minuten) kommt jeder, der noch im Turnier-Tab oder in der Turnier-Lobby ist, automatisch ins Main-Menü (einmal pro Siegerehrung, `cer-home`).

## Sound-Lautstärke

- Bei jedem hochgeladenen Sound für alle (ApoRed-Musik, Sound bei richtiger und falscher Antwort, seltene Musik, Siegerehrungs-Musik) gibt es den Regler „🔊 Lautstärke für alle“ (0 bis 100 %). Gespeichert als `vol` im `media`-Dokument bzw. `settings.cerVol`.
- Technik: `audCap(audio, cap, vol)` legt mit `audVol` eine Hülle um `audio.volume`, jede Lautstärke, die das Spiel setzt, wird mit `vol` malgenommen. Neue Sounds bekommen den Regler, wenn sie `audCap(…, vol)` und `capHTML(key, cap, vol)` nutzen.

## Sound-Länge

- Bei jedem hochgeladenen Sound und jeder Musik gibt es das Feld „⏱️ Nur die ersten … Sekunden“ (leer = ganz): ApoRed-Musik und die beiden ApoRed-Sounds, seltene Musik (gespeichert als `cap` im jeweiligen `media`-Dokument, gilt für alle), Siegerehrungs-Musik (`settings.cerCap`, bei YouTube über `end=`) und Quiz-Musik (nur dieses Gerät).
- Ohne Schleife hört der Sound nach der Zeit auf, mit Schleife fängt er dann wieder von vorn an (`audCap`). Neue Sounds bekommen das Feld mit `capHTML()` und `audCap()`.

## Seltene Überraschung

- Optionen → Musik (und Aussehen) → „🍀 Seltene Überraschung“ (nur Spielleiter): eine MP3 (bis 10 MB) und ein Hintergrundbild (wird auf 1920 px verkleinert) hochladen.
- „✂️ Ausschnitt & Handy-Vorschau“ beim Hintergrund: zeigt, wie das Bild am PC und am Handy aussieht, und legt per Tipp den wichtigsten Punkt und den Zoom fest (Feld `f` in `media/rare_bg`, gilt für alle Geräte).
- Bei jedem Seitenaufruf wird pro Gerät einmal gewürfelt: Mit der eingestellten Chance (Standard 1 %) kommen MP3 und Bild **nur zusammen** – die MP3 läuft statt der erzeugten Hintergrundmusik (in Schleife, gesteuert über den ♪-Knopf), und das Bild ist gleichzeitig Hintergrund der ganzen Seite.
- Trifft die Überraschung, wird die Musik für diesen Besuch automatisch angeschaltet (auch bei Spielern, die sie aus hatten; Lautstärke 0 wird auf 45 % gesetzt). Schaltet der Spieler sie danach über ♪ aus, bleibt sie aus.
- Eine gemeinsame Chance (0,1–100 %, gespeichert in beiden Dokumenten), „Bei mir testen“ zeigt beides zusammen nur auf dem eigenen Gerät bis zum Neuladen.
- Gespeichert in `media/rare_music` und `media/rare_bg` (Stücke wie die ApoRed-Musik), Chance im Feld `p`.

## Shop

- Ober-Tab „Shop“ zwischen Turnier und Spiele. Versteckt, bis der Spielleiter ihn unter **Optionen → Shop** mit „Shop für alle Spieler anzeigen“ freischaltet (`meta/settings.shop`). Der Spielleiter sieht den Tab immer (in der Spieler-Ansicht nicht).
- Oben rechts „⭐ Deine Punkte“, darunter beliebig viele Reihen (Anzahl unter Optionen → Shop mit − / ＋, Reihenfolge mit ▲ ▼), jede mit optionalem Übertitel, und quadratischen Angeboten, die man nach links und rechts wischt (am PC mit Pfeilen).
- Antippen öffnet das Angebot groß (Bild, Preis, Währung, Beschreibung) mit „Einlösen“. Einlösen schickt ein Ticket (Bereich „Shop“) an den Spielleiter; Kostet das Angebot „Punkte“ (Währung `Punkte`), werden die Punkte aus dem Level-System beim Einlösen im selben Schreibvorgang abgezogen; reichen sie nicht, ist „Einlösen“ gesperrt. Andere Währungen ziehen nichts ab.
- Alles wird unter Optionen → Shop eingestellt: Reihen anlegen, benennen, löschen; Angebote mit Bild, Name, Preis, Währung und Beschreibung, verschieben, löschen. Daten: `meta/shop`, Bilder in `shopimg/{id}` (quadratisch zugeschnitten), Originale fürs spätere Neu-Zuschneiden in `shopsrc/{id}`. Beim Hochladen öffnet sich der Zuschnitt (ziehen, rein- und rauszoomen, außerhalb des Bilds wird schwarz), später per „✂️ Zuschneiden“.

## Level-System

- Jeder Spieler hat ein Level von 1 bis 100 und ⭐ Punkte für den Shop. Gespeichert in `lvl/{spielerId}` (`xp`, `pts`, `day`, `g` = schon belohnte Spiele, `ts`). Das ersetzt das alte Level aus den eingetragenen Videospielen.
- Spiel bis zum Ende gespielt (nicht vorzeitig beendet): +10 XP, +1 Punkt. Gewonnen (mindestens 2 Teilnehmer, Bots zählen mit): +100 XP, +10 Punkte zusätzlich. Erster Besuch am Tag (deutsche Zeit): +50 XP, +5 Punkte.
- Level 1→2 braucht 100 XP, danach jedes Level 50 XP mehr, ab Level 20 je 100 mehr, ab 50 je 200, ab 70 je 300, ab 90 je 600 (`LV_NEED`). Level 100 bei 604.950 XP.
- Status alle 10 Level (`LV_ST`): Bronze (1–9), Silber, Gold, Platin, Diamant, Meister, Großmeister, Champion, Legende, Mythisch (90–99), Max (100). Die Ringfarbe des Levels zeigt den Status.
- Der Tagesbonus hängt am Datum im Server-Dokument (`day`), mehrfaches Einloggen oder Neuladen am selben Tag gibt ihn nicht erneut.
- Das Gerät des Spielers schreibt selbst, dafür braucht es die User-ID (sonst Hinweis im Profil). Firestore-Regel: nur der Spieler selbst (oder der Spielleiter), höchstens +500 XP / +50 Punkte pro Schreibvorgang.
- Anzeige im Profil (Level, Fortschritt, Punkte, „So bekommst du XP“) und oben im Shop.

## Vorlage: The Game Awards 2026
Im Formular „+ Neue Ankündigung“ (nur Admin) füllt der Knopf „🏆 Vorlage: The Game Awards 2026“ alles aus: Countdown auf 11.12.2026, 1:30 Uhr deutscher Zeit (= 10.12. 16:30 Uhr Los Angeles), Text mit den 6 Nominierten für Spiel des Jahres (Stand 17.11.2026). Trailer-Link selbst eintragen, dann veröffentlichen. Der Text behält Zeilenumbrüche, auch in der großen Ansicht der letzten 5 Stunden.
Bild: Jede Ankündigung mit „Game Awards“ im Titel ohne eigenes Bild zeigt das eingebaute Game-Awards-Bild (`TGA_IMG`, auch `img:'builtin:tga26'`).
Attack on Titan 3 zählt bis zur Digital Deluxe Edition (72 Stunden Early Access = So, 7.12.2026, 00:00 Uhr deutsche Zeit, `AOT3_EA`). Bestehende Daten stellt `newsFix()` einmalig um, sobald ein Admin die Seite offen hat: neues Datum, neuer Text (nur wenn der alte Standardtext drinsteht), Attack on Titan über die Game Awards. Erkennt sich am alten Datum, danach passiert nichts mehr.

## Metro 2039

- Countdown-Ankündigung „Metro 2039“ (4. Februar 2027, 0:00 Uhr deutsche Zeit, Bild eingebaut als `builtin:metro2039`). Der Admin-Browser hängt sie einmalig unten an (`newsFix`, gemerkt in `news-metro2039`), danach lässt sie sich normal verschieben oder löschen.

## Fortnite-Serverstatus in Ankündigungen

- Im Formular „+ Neue Ankündigung“ gibt es den Schalter „🎮 Fortnite-Serverstatus live anzeigen“ (Feld `fn:true` in `meta/news`). Die Ankündigung zeigt dann groß „Kann man spielen? JA / NEIN“, dazu „Voraussichtlich spielbar ab … · noch ca. …“ (`fnAt`, deutsche Zeit, optional) und betroffene Dienste.
- „🎮 Vorlage: Fortnite-Downtime“ (für jedes Update, immer wieder nutzbar) füllt Titel und Text aus und setzt „Server sind gerade offline“. „Spielbar ab“ bleibt leer; trägt Epic eine Wartung mit Endzeit ein, erscheint die von selbst.
- Quelle ist die öffentliche Statusseite von Epic (`status.epicgames.com/api/v2/summary.json` und `scheduled-maintenances.json`, Gruppe „Fortnite“), jede Minute, nur solange es eine solche Ankündigung gibt. Hat Epic eine laufende Wartung mit Endzeit eingetragen, steht diese Zeit da („laut Epic“).
- Die Statusseite zeigt bei Season-Downtimes oft trotzdem „Operational“. Darum hat der Admin an der Ankündigung drei Knöpfe (`fnm`): „🔴 Noch offline“ (NEIN, bis Epic eine Fortnite-Wartung abschließt, die nach dem Drücken endet), „🟢 Jetzt spielbar“ (JA für alle) und „🤖 Automatisch“ (nur Epic-Statusseite). Springt es auf JA, kommt bei allen eine Meldung mit Ton.

## Handy-Nachrichten (ntfy)

- Optionen → „📱 Handy-Nachrichten“ (nur Admin): dein Thema mit Anleitung, und pro Spieler ein Schalter „📱 an/aus“. Eingeschaltete Spieler bekommen ein eigenes zufälliges Thema (`settings.push.on`) und sehen unter Optionen ihre Anleitung. Empfangen geht mit der kostenlosen App „ntfy“.
- **Neue Ankündigung:** schickt die Webseite beim Veröffentlichen sofort an alle (dein Thema + freigeschaltete Spieler). Ebenso „🟢 Jetzt spielbar“ an einer Fortnite-Ankündigung.
- **Countdown abgelaufen** und **Fortnite automatisch wieder online:** GitHub Action `.github/workflows/push.yml` mit `.github/push.py`, alle 5 Minuten (GitHub startet das oft deutlich später). Liest `rooms/<Raum>/meta/news` und `meta/settings`; dafür braucht GitHub einmal den Raum-Schlüssel als Secret `DARKIME_ROOM` (Anleitung beim Admin unter Optionen → Handy-Nachrichten). Merkt sich Gesendetes im Actions-Cache. Gilt für alle aktuellen und künftigen Ankündigungen.
- **Termin geändert:** ⏰ an einem Countdown (nur Admin) ändert Datum/Uhrzeit und schickt sofort „📅 Verschoben: …“ mit dem neuen Termin.
- **Fortnite: neue Zeit:** ändert Epic das geplante Ende der laufenden Wartung, schickt die GitHub Action „⏰ Fortnite: neue Zeit“.
- **Ankündigungen verschwinden** 24 Stunden, nachdem sie vorbei sind (Countdown abgelaufen bzw. Fortnite wieder online). Sie werden nur ausgeblendet, die Daten bleiben in `meta/news`. Reine Text-Ankündigungen bleiben, bis du sie löschst.
- Die Themen stehen in `meta/settings` und sind damit nicht geheim. Wer eins kennt, bekommt nur dieselben Ankündigungen.

## Fortnite-Wächter (Push aufs Handy, nur für dich)

- GitHub Action `.github/workflows/fortnite-watch.yml` prüft jede Minute Epics Statusseite und schickt über **ntfy.sh** eine Push-Nachricht, sobald die laufende Fortnite-Wartung vorbei ist (höchstens knapp 6 Stunden lang).
- Empfangen: App „ntfy“ installieren und das Thema aus der Workflow-Datei (`TOPIC`) abonnieren. Nur wer das Thema kennt, bekommt die Nachricht.
- Starten: auf GitHub unter Actions → „Fortnite-Server-Waechter“ → „Run workflow“, oder die Datei `.github/fortnite-watch.txt` ändern und pushen.

## Trailer zu Ankündigungen

- Jede Ankündigung kann einen Trailer-Link haben (beim Anlegen oder später über 🎬 an der Ankündigung). Dann steht dort „🎬 Trailer ansehen“, auch groß im Main-Menü-Countdown. YouTube-Links laufen direkt auf der Seite (youtube-nocookie), andere Links öffnen sich in einem neuen Tab. Feld `trailer` in `meta/news`.
- **Am PC** klappt der Trailer groß direkt unter der Ankündigung auf (Knopf wird zu „✕ Trailer schließen“, Esc schließt auch). Der Player liegt über einem Platzhalter außerhalb von `#main`, damit das Video beim Neuzeichnen der Seite nicht neu startet.
- **Am Handy** öffnet er sich im Vollbild und dreht quer (Android über die Bildschirm-Sperre; auf dem iPhone, wo das nicht geht, wird das Video im Hochformat um 90° gedreht). ✕ oben rechts schließt.
- Solange ein Trailer läuft, ist die Hintergrundmusik aus.

## Main-Menü-Bild im Weihnachts-Look

- Solange der Weihnachts-Look aktiv ist (1.–30. Dezember oder Vorschau), wird das große DARKIME-Bild winterlich: Mond statt Sonne, Schneeboden, fallender Schnee, Lichterkette, Tannenbaum, Weihnachtsmützen für Mädchen und Katze und „🎄 Frohe Weihnachten“. Danach automatisch wieder normal.

## Chat (Global und privat)
Unten rechts (über dem ♪-Knopf) sitzt immer ein kleiner 💬-Knopf, auch auf dem Handy. Er öffnet den Chat:
- **🌍 Global**: alle sehen die Nachricht.
- **＋ Privat**: Spieler suchen (oder „Spielleiter“) und nur dieser Person schreiben. Jede private Unterhaltung bekommt einen eigenen Reiter.
- Neue Nachrichten zeigen eine rote Zahl am Knopf; private Nachrichten bei geschlossenem Chat zusätzlich einen kurzen Hinweis mit Ton.
- Nachrichten bis 300 Zeichen, gezeigt werden die letzten 300. Der Spielleiter kann globale Nachrichten löschen.
- Gespeichert in `rooms/{raum}/chat`. Schreiben darf nur der Spieler selbst (Spieler-Schlüssel) oder der Spielleiter, siehe `firestore.rules`.
- Hinweis: Private Nachrichten sind im Chat nur für die beiden sichtbar, liegen aber ohne Verschlüsselung in der Datenbank. Wer sich technisch auskennt, könnte sie dort lesen. Für Geheimes also nicht nutzen.

## Schießstand (Raum-Spiel, alle gleichzeitig)
In der Spielauswahl unter „👥 Für mehrere Spieler“. Alle schießen mit dem **Sniper** gleichzeitig auf Zeit auf dieselben Zielscheiben (gleicher Zufallswert für alle, Feld `uno` mit `g:'ss'`).
- **Punkte:** äußerer Ring 1, dann 2, 3, roter Ring 4, der **gelbe Punkt in der Mitte 7**. Scheibenradius 0,62 m (`SS_R`), der gelbe Punkt ist 7,5 % davon (`SS_GOLD`).
- **Scheiben** stehen still, fahren links/rechts, hoch/runter, vor/zurück oder tauchen kurz aus dem Boden auf, in 9 bis 30 m Entfernung. Je weiter die Runde, desto weiter weg und schneller.
- **Sniper:** in der Hand wie bei Ego-Shootern: kleines 3D-Modell (`ssGunModel`, Meter) rechts unten, Lauf zeigt geradeaus ins Bild; `ssWeapon` projiziert die Flächen perspektivisch, lässt Rückseiten weg, zeichnet von hinten nach vorne und schattiert nach Licht. Holzschaft, Stahl-Lauf mit Mündungsbremse, Kammerstängel, Zielfernrohr mit Ringen und Türmen. Bewegt sich leicht mit dem Zielen, Rückstoß drückt es zurück und hoch. Zielfernrohr zum Ranzoomen (leichtes Wackeln), Kugel trifft sofort, 1,1 s Nachladen, ohne Zielfernrohr große Streuung.
- **Einstellungen (Host):** Dauer 1 / 1,5 / 2 / 3 Minuten; Zielscheiben bewegen sich oder stehen still (`cfg.mv`); Schwierigkeit:
  - **Leicht:** freie Sicht, keine Hindernisse.
  - **Mittel:** 4 bis 5 Hindernisse (Kisten, Mauern, Heuballen, Fässer), etwa jede dritte Scheibe steht halb dahinter.
  - **Schwer:** 8 bis 10 Hindernisse, dazu hohe Bretterwände; viele Scheiben stehen dahinter, mit Bewegung verstecken sie sich und schauen nur kurz seitlich raus. Außerdem schneller und weiter weg.
  - Hindernisse kommen aus demselben Zufallswert, sind also bei allen gleich. Ein Schuss ins Hindernis zählt als „Deckung“ (0 Punkte), auch Bots treffen verdeckte Stellen nicht.
- **Anzeige:** nur die Punkte (Rangliste und Ergebnis), keine Treffer-Quote.
- **Steuerung PC:** Maus zielt, rechte Maustaste oder Shift/Leertaste = Zielfernrohr, Linksklick = Schuss. **Handy:** Finger auflegen und ziehen (Zielen relativ, zoomt automatisch), loslassen schießt.
- **Mitspieler sehen:** Treffer der anderen (auch Bots) erscheinen auf den eigenen Scheiben als farbiges Einschussloch mit Name und Punkten; rechts die Live-Rangliste. Jeder schreibt seinen Stand höchstens alle 1,4 s (`uno.p.<Spieler>`, mit den letzten Treffern `lh` als Liste von `{o, r, u, v}`).
- **Bots:** Mit „🤖 Bot dazu“ in den Raum holen; der Host lässt sie mitschießen (Leicht/Mittel/Schwer = langsamer/ungenauer bis schnell/genau).
- **Wertung:** Platz 1 bis 3 bekommen 3/2/1 Punkte im Raum-Highscore (ab 2 Spielern).
- **Turnier:** Über das Glücksrad als Server-Spiel wählbar. Je 5 Schießstand-Punkte = 1 Turnierpunkt, der Sieger bekommt 3 extra (Bots bekommen keine Turnierpunkte).

## ApoRed: Zuschauen nach dem Ausscheiden
Wer raus ist (oder ausgestiegen, oder nur zuschaut), sieht live die Frage eines Spielers, der noch spielt: automatisch den, der am weitesten ist, per Knopf jeden anderen. Gezeigt werden Frage, Antworten, benutzte Joker (50:50, Publikum, Telefon-Antwort) und die Zeit. Die eigene Auswahl vor dem Einloggen sieht man nicht (wird nicht gespeichert). Das eigene Ergebnis steht dabei als Zeile oben.

## Chat-Knopf im Spiel
Wenn der Pause-Knopf da ist (im Spiel), sitzt der 💬-Knopf genau darüber statt darauf.

## ApoRed: Live mitschauen
Ausgeschiedene und Zuschauer sehen beim beobachteten Spieler live, welche Antwort er antippt („überlegt bei B …“), welche er einloggt und ob sie richtig war. Dafür schreibt jeder Spieler `uno.pr.<id>.pk = {lv, i, l, ok, t}`; Bots tippen erst an, loggen dann ein und lösen danach auf. Mitspieler, die noch spielen, sehen das nicht.

## Schiffe versenken: Gegner-Flotte
Liste aller Schiffe des Gegners (bzw. des angesehenen Gegners im Krieg-Modus): versenkt oder fehlt noch. Am großen PC-Bildschirm rechts, auf mittleren Bildschirmen unter der Spielerliste, auf dem Handy über den Knopf „🚢 Gegner-Schiffe“ ein- und ausblendbar.

## Flugrennen (Raum-Spiel, alle gleichzeitig, 3D)
In der Spielauswahl unter „👥 Für mehrere Spieler“. Flugrennen in echtem 3D (eigener kleiner WebGL-Renderer, keine Bibliothek) durch einen Wüsten-Canyon mit Fluss. Feld `uno` mit `g:'fl'`.
- **Ziel:** so viele Ringe wie möglich einsammeln (durch die Mitte fliegen). Wer an einem Ring vorbeifliegt, verliert ihn und fliegt einfach weiter (kein Zurücksetzen). Am Ende zählen die gesammelten Ringe, bei Gleichstand die Zielzeit. Im Spielstand: `cp` = gesammelte Ringe, `ni` = nächster Ring.
- **Ziellinie:** 70 m (`FL_FIN`) hinter dem letzten Ring steht ein Zieltor (`C.finish`, `flFinishMesh`): rot-weiße Pfosten, Zielflagge (Schachbrett-Banner) und Tafel „ZIEL“. Fertig ist man erst, wenn man nach dem letzten Ring durch diese Linie fliegt; die Zielzeit wird dort gemessen (Bots: gleicher Abstand).
- **Kein Turbo mehr (Dezember):** Turbo, Turbo-Knopf und ⚡-Power-ups sind raus. Tempo `FL_SPEED` 61 (erst 72, dann 15 % langsamer; Bots 44/51/58), Lenken und Hoch/Runter reagieren ebenfalls 30 % schneller, damit die Kurven gleich eng bleiben. Ein Rennen dauert ca. 2:05. Ringabstand 72,75 m (3 % kürzer als die früheren 75 m).
- **Keine Abzweigungen mehr:** Der enge Weg mit dem 3-Ringe-Tunnel (Felsrücken, `forks`/`htun`) wird nicht mehr erzeugt; der Code dafür ist noch da, falls er zurückkommen soll.
- **Kurven und Höhen (Dezember):** Eine dritte, kurze Welle im Canyonverlauf macht scharfe Links-rechts-Kurven (engster Radius ca. 43 m statt 99 m). Ein Höhenprofil `C.el(z)` hebt und senkt den ganzen Canyon in langen Wellen um bis zu ±31 m (Steigung bis ca. 13°, die ersten 60 m flach): Boden, Wände, Fluss, Deko, Säulen, Ringe, Tunnel und Decke gehen mit. Seitliche Doppelringe rücken in engen Kurven nach innen, damit sie nicht in der Wand hängen.
- **Häuser:** Lehmhäuser (mit Tür, Fenstern, Holzbalken, teils zweistöckig) unten im Canyon und Felsenhäuser in Stufen an den Canyonwänden auf einem Felsvorsprung mit Leiter. Sie haben Trefferzonen wie die übrige Deko.
- **Strecke:** immer 90 Ringe (`FL_LENS`; ohne Absturz ca. 2:20 Flugzeit bis zur Ziellinie), immer die schwere Strecke (Leicht/Mittel und Kurz/Mittel gibt es nicht mehr; alte Einstellungen werden ignoriert). Enges Zickzack (Ringe abwechselnd weit links und rechts, alle 75 m), kleine Ringe auf allen Höhen, Felssäulen, alle 12 Ringe ein **Tunnel** durch einen Felsblock und alle 9 Ringe ein **Zugwaggon**, durch den man fliegen muss. Der Ring vor Tunnel und Waggon liegt gerade und flach davor. Das Gelände wird stückweise gebaut, wenn man in die Nähe kommt, und hinter einem wieder freigegeben.
- **Abzweigungen** (etwa alle 15 Ringe): Vorher erscheint „⚠ Links/Rechts Tunnel: 3 Ringe“. Rund um die Abzweigung läuft der Canyon **gerade** (von 60 m vor bis 60 m nach der Abzweigung; der Übergang über 250 m wird in der Steigung gemischt, daher keine engeren Kurven als sonst). Die Canyon-Mitte ist deshalb eine Tabelle (`XT`, 1 m Schritte). Vom mittigen Ring davor bis zum 1. Ring und vom 3. Ring bis zum mittigen Ring danach sind es je 150 m. Der Canyon wird breiter, ein Felsrücken (nur von 30 m vor dem 1. bis 30 m nach dem 3. Ring) teilt ihn:
  - Breiter Weg = **1 großer grüner Ring**.
  - Enger Weg = **3 kleine rote Ringe auf einer Geraden**: alle drei liegen in einem **Tunnel durch einen Berg** (`C.htun`, Röhre 5 m, Trefferradius 3,6 m, rot-weißer Rand am Eingang), Eingang 30 m vor dem 1., Ausgang 30 m nach dem 3. Ring. Die Ringe sind so groß wie die Röhre innen: Wer heil durchkommt, hat alle drei. Der Berg ist Gelände (oben flach), die Röhre wird darin ausgehöhlt und von einem Felsblock mit Loch abgedeckt.
  - Ringe des anderen Wegs zählen still als verpasst (auch mehrere Ring-Ebenen in einem Schritt). Absturz in der Abzweigung: Neustart am letzten Ring auf dem eigenen Weg. Bots: Stufe Schwer nimmt den engen Weg, die anderen den breiten.
- Hohe Deko steht nie auf der Linie zwischen den Ringen; nach einem Neustart zählt Deko 1,5 s lang noch nicht.
- **Optik:** Oberflächen werden im Shader aus der Weltposition berechnet (keine Bilddateien): Fels mit Gesteinsschichten, feinen Linien, Rissen und Körnung, Sand mit Rippeln und Körnern, Deko mit Körnung, Wasser mit Wellen und Sonnenglanz. Feineres Geländegitter (3,5 × 3 m), am Handy höchstens 1,5-fache Pixeldichte. Fluss mit grünem Ufer, Palmen, Bäume, Kakteen, Büsche und Felsbrocken, oben auf den Tafelbergen Bäume und Büsche, Sonne am Himmel.
- **Deko hat Trefferzonen** (senkrechte Zylinder je Pflanze/Fels, mit 2 m Spielraum für die Flügel): Wer dagegen fliegt, explodiert.
- **Drei Welten** (`FL_MAPS`, Host wählt vor dem Rennen, `cfg.map`; gleiche Regeln und Strecke): 🏜️ Wüsten-Canyon (wie bisher), 🏔️ Alpen (höhere graue Wände mit Schnee oben, Schneeberge dahinter, grünes Tal, türkiser Bach; Deko `flDeco2`: Nadelbäume, Bauernhäuser, Kühe, Felsen), 🦇 Höhle (Decke `C.ceil` 64–80 m, zu den Wänden hin tiefer; Absturz an der Decke; kein Himmel, dunkler Nebel ab 90 m; Tropfsteine von unten und oben mit Trefferzonen, leuchtende Kristalle und Pilze als eigenes leuchtendes Mesh, Säulen bis zur Decke). Farben je Welt in `FL_PAL` (`flPal` wird beim Rennstart gesetzt), Himmelsfarben als Shader-Uniform `uS0/uS1`.
- **Andere Flugzeuge** sind halb durchsichtig (Alpha 0,42) und haben keine Kollision.
- **Doppelringe** (etwa alle 15 Ringe, versetzt zu den Abzweigungen): zwei Ringe weit links und rechts (einer tief, einer hoch) auf derselben Ebene quer zum Canyon (`px/pz` = Ebenenpunkt, damit die Reihenfolge egal ist). Nur einer ist schaffbar; Bots nehmen den linken (`br:'x'` = auf keinem Bot-Weg). Mit den Abzweigungen sind höchstens 80 von 90 Ringen möglich.
- **Flugzeug:** gerundeter Rumpf (oben Spielerfarbe, Bauch hell), Glaskanzel, Propeller (dreht sich, eigenes Modell `flPropMesh`), Fahrwerk, Querruder, helle Flügelspitzen mit Positionslichtern. Gleiche Maße wie vorher, die Trefferzone hängt nur am Mittelpunkt.
- **Ton:** weiches Rauschen mit tiefem Brummen statt Sägezahn-Motor.
- Absturz (Boden, Wand, Säule, Tunnelfels, Waggon, Deko): Explosion an Ort und Stelle, nach **1,5 Sekunden** (`FL_WAIT`) Neustart am letzten Ring, die Zeit läuft weiter. **↺ Reset**-Knopf oben links im Bild (nur am Handy; am PC Taste R, steht auch beim Start-Countdown) macht dasselbe ohne Explosion, falls man sich verfliegt.
- **Steuerung PC:** Pfeiltasten/WASD lenken. **Handy:** Finger aufs Bild und ziehen wie ein Joystick.
- Jeder schreibt seine Position höchstens alle 1,4 s und bei jedem Ring (`uno.p.<Spieler>`). Bots fliegen die Ideallinie ihres Wegs mit fester Geschwindigkeit je Stufe und treffen je Stufe 62 / 76 / 88 % der Ringe (für jeden Ring fest ausgewürfelt, auf allen Geräten gleich, ohne Schreibzugriffe).
- Zeitlimit: Ringe × 16 s + 40 s. **Wertung:** Raum-Highscore 3/2/1 für Platz 1–3 (ab 2 Spielern). Turnier: je 5 Ringe 1 Punkt (gerundet) plus Platz 1/2/3 = 5/3/1 extra (`flTourPts`), Bots zählen bei den Plätzen, bekommen aber nichts.


**Schwieriger (Dezember):** Ringe 5,5 m statt 7,5 m (breiter Weg der Abzweigung 7 m, Waggon 3,6 m), Trefferzone nur noch 0,2 m statt 0,6 m über den Rand. Der Tunnel auf dem engen Weg ist enger (Röhre 4,2 m, Trefferradius 2,8 m, Ringe 2,6 m), steigt an (1. Ring 6 m tiefer, 3. Ring 6 m höher als der mittlere) und hat den Eingang tief unten nur 16 m vor dem 1. Ring; davor läuft der Boden als Rampe aus. Man muss also früh absinken, genau einfliegen und in der Röhre hochziehen.
## Siegerehrung (Turnier)
In den Einstellungen unter „Turnier“: **👀 Vorschau ansehen** (nur für den Spielleiter) und **📣 Für alle zeigen** (setzt `settings.cer` = Zeitpunkt; jedes Gerät, das die Seite offen hat, zeigt sie einmal, solange sie höchstens 2 Minuten alt ist; geschlossen = `cer-seen` im Browser).
Ablauf (`cerShow`, ca. 17 s): dunkle Bühne mit drehenden Lichtstrahlen (kein Trommelwirbel) → **„Platz 3“** groß, Bronze-Treppchen fährt hoch, Karte (Bild, Name, Punkte, Preisgeld) fällt darauf → **„Platz 2“** (Silber) → langer Trommelwirbel → **„Platz 1“** mit Lichtblitz, goldenen Strahlen, Krone, Fanfare und Konfetti → „Herzlichen Glückwunsch!“ + Schließen. **Musik:** Link (YouTube oder MP3) in `settings.cerMusic` läuft auf allen Geräten (YouTube über ein unsichtbares Video-Fenster, Startzeit aus `t=`); eine MP3 von diesem Gerät (IndexedDB-Schlüssel `cermusic`) geht vor und läuft nur dort. Mit Musik keine erzeugten Klänge, die Hintergrundmusik pausiert. Daten aus `standings()` (im Team-Modus die Teams); fehlen Plätze, stehen dort Platzhalter „Spieler A/B/C“. Escape schließt.

## Autorennen (Raum-Spiel, alle gleichzeitig, 3D)
In der Spielauswahl unter „👥 Für mehrere Spieler“. Autorennen in 3D mit derselben kleinen WebGL-Technik wie der Flugrennen (`flGL`, `flDraw`, `FLM`). Feld `uno` mit `g:'rc'`.
- **Drei Karten** (`RC_MAPS`, der Host wählt sie vor dem Rennen, `cfg.map`), jede fährt sich anders:
  - 🏁 **Grand Prix:** Rennstrecke (Fahrbahn 10 m, Leitplanke 13 m von der Mitte), Tribünen, Boxengasse, Startampel, Randsteine, Kiesbetten, 2–3 Haarnadeln, Hügel bis ±25 m.
  - 🏔️ **Alpen:** schmale Bergstraße (8,4 m, Stahl-Leitplanke 8 m von der Mitte, schmaler Grasstreifen), 4–5 Serpentinen (engste Kurve 17 m), Höhen bis etwa ±70 m. Mittellinie gestrichelt, orange-schwarze Schneestangen. `rcAlps`: Dörfer mit Bauernhäusern (weißes Erdgeschoss, Holz-Obergeschoss, Balkon mit Blumen, grüne Fensterläden, Satteldach, Kamin), Kirche mit Zwiebelturm und Uhr, Kühe, Heustadel, rot-weiß-rote Fahnen und Banner am Start, dichte Nadelwälder, hohe Schneeberge nah.
  - 🌈 **Regenbogen-Weltraum** (`rcSpace`, eigenes Design, keine Kopie): leuchtende Fahrbahn in 7 Regenbogenfarben (11 m), schwarzer Himmel mit Sternen, Planeten (einer mit Ring), schwebende Felsbrocken. Leitplanken nur in engen Kurven (`T.rail`), sonst fällt man über den Rand (1,6 s, dann Neustart in der Mitte). Rutschig (Haftung 6,5 statt 12), Turbo-Pfeile alle 350 m (`T.pads`, kurz +12 m/s über Höchsttempo).
- **Bots** sind stärker als früher (Schwer: 57 m/s, Querbeschleunigung 34) und fahren innerhalb der schmaleren Fahrbahn.
- **Runden** wählt der Host vor dem Rennen: 1, 2, 3, 5 oder 10 (`RC_LAPS`). Wer zuerst alle Runden schafft, gewinnt; sonst zählt die gefahrene Strecke (`pg`, Meter ab der Startlinie).
- **Strecke** (`rcTrack`): jedes Rennen neu aus dem Zufallswert, geschlossene Kurve durch 26–31 Punkte (Radius 620–860 m, viele Kurven), 2–3 davon weit nach innen gezogen (Haarnadeln, engste Kurve 24 m Radius), eine Runde ist etwa 6–7,5 km lang, Mittellinie alle 2 m. **Höhen:** Summe von 4 Wellen über die Runde (bis etwa ±25 m, Steigung höchstens etwa 7 %); bergauf bremst, bergab schiebt. Boden (`rcGround`): nahe der Strecke 1,4 m unter der Fahrbahn (ein Rasenstreifen entlang der Strecke liegt darüber), weiter weg sanfte Hügel. Geprüft wird: keine Kurve enger als 40 m Radius, keine Stelle näher als 52 m an einem anderen Teil der Strecke. Start/Ziel liegt auf dem geradesten Stück.
- **Optik:** Asphalt (Shader `uTex 4`), Rasen mit gemähten Streifen (`uTex 5`), weiße Randlinien, rot-weiße Randsteine und Kiesbetten in Kurven, Leitplanken (in Kurven rot-weiß mit Reifenstapeln), Schachbrett-Startlinie und Startplätze, Startampel-Brücke mit 5 Lichtern, drei Tribünen mit Zuschauern und Dach, Boxengebäude mit Garagen in Teamfarben, Werbetafeln, Wälder überall plus ein dichter Baumgürtel links und rechts der Strecke (je näher, desto dichter), Berge mit Schnee. Wagen mit Kanzel, Heckflügel, Licht, Streifen und vier Rädern (drehen sich, vorne mit Lenkeinschlag).
- **Fahren:** PC W Gas, S Bremse (im Stand rückwärts), A/D lenken (Pfeiltasten gehen auch), Shift = Drift, R zurück auf die Strecke. Handy: Gas von selbst, Finger ziehen = lenken, nach unten = bremsen, Knopf 🌀 Drift (halten), Knopf ↺ Reset.
- **Drift:** ab 50 km/h beim Lenken. Fahrtrichtung `vd` folgt dem Wagen (`yw`) nur langsam (Haftung 2,5/s statt 12/s), 60 % mehr Einlenken, Tempoverlust je nach Driftwinkel, Reifenqualm und Quietschen. Nach mehr als 1 s Drift beim Loslassen Drift-Boost (bis +6 m/s). `vd` wird mit abgeglichen, damit andere das Auto richtig weiterrutschen sehen.
- **Zusammenstöße:** je Auto zwei Kreise (vorn/hinten, Radius 1,05 m); man wird herausgeschoben, Stoß mit Faktor 0,8 auf die Geschwindigkeit (auffahren = langsamer, angeschoben = schneller). Jedes Gerät rechnet nur sein eigenes Auto, Bots fahren ihren Plan. Rasen bremst (max. 24 m/s), Leitplanke schiebt zurück und kostet Tempo (kein Unfall). Falsche Richtung wird angezeigt.
- **Windschatten:** erst ab 140 km/h (`RC_SLIPV`, voll ab 162 km/h), 4–20 m direkt hinter einem anderen Auto (`RC_SLIPL`) (seitlich höchstens 2,6 m, gleiche Richtung): bis zu +8 m/s Höchsttempo und +40 % Beschleunigung, je näher desto mehr (`rcc.slip`). Anzeige „💨 Windschatten“ über dem Tacho und Fahrtwind-Striche. Sichtbar in der Welt: hinter jedem anderen Auto ab 140 km/h je zwei weiße Luftlinien links und rechts, so lang wie die Windschatten-Zone. Kamera am Handy näher am Auto (6,3 m statt 8,5 m) und beim Flug näher am Flugzeug (10 m statt 15 m). Bots selbst bekommen keinen Windschatten (ihr Tempo ist vorausberechnet), geben aber welchen.
- **Anzeige:** Zeit, Runde, Platz, Tacho in km/h, schnellste Runde ⭐, Mini-Karte mit allen Autos, Startampel groß im Bild.
- **Bots:** Tempo-Plan je Stufe (Höchsttempo und Kurventempo, vorher bremsen), einmal pro Rennen auf jedem Gerät gleich vorausberechnet (`rcBotPlan`); innen in den Kurven.
- Jeder schreibt seinen Stand höchstens alle 1,2 s und bei jeder Runde (`uno.p.<Spieler>`). Zeitlimit: Runden × Rundenlänge / 18 m/s + 60 s.
- **Wertung:** Raum 3/2/1 für Platz 1–3 (ab 2 Spielern). Turnier: Platz 1–6 = 10/7/5/3/2/1, Bots zählen bei den Plätzen, bekommen aber nichts.

## Keine Raum-Highscores mehr bei den Spielen
Bei den normalen Raum-Spielen gibt es keine Highscore-Anzeige mehr: kein Highscore-Kasten unter dem Ergebnis, kein „🏆 Highscore“-Knopf im Raum, keine „+3/+2/+1“-Abzeichen und keine Hinweise darauf in Regeln und Texten. Im Turnier bleibt die Regelkarte mit den Turnierpunkten. Im Hintergrund wird das Feld `hs` im Raum weiter hochgezählt (`lobbyAward`), es wird nur nicht mehr angezeigt.

## Ich habe die Lizenz nicht bezahlt (Kletterspiel)

- Raum-Spiel (`kind:'lz'`, Daten in `uno` mit `g:'lz'`), 3D wie bei „Only Up“, mit derselben WebGL-Technik wie Flugrennen und Autorennen. Alle klettern gleichzeitig, Bots klettern mit.
- Story: Vor dem Start (16 s Countdown) läuft ein Dialog in fünf Texten: „Guten Tag, hier ist das Finanzamt.“ – „Habe ich gewisse Sachen nicht bezahlt?“ – „Sie haben keine Lizenz für Ihren Limonadenstand.“ – „Doch, natürlich! Hinter Ihnen liegt sie!“ Die drei Beamten drehen sich um, und man rennt los. Finanzamt-Gebäude mit goldenem Klötzchen-Schriftzug.
- Oberflächen im gemeinsamen Shader (`FL_FS`, `uTex`): 6 Holz, 7 Metall (mit Glanz, Nieten, Rost), 8 Stein/Beton, 9 Wolke, 10 Akten. Jede Kurs-Box bekommt das Material passend zu ihrer Themenfarbe (`LZ_THEMES[].m`, `lzMat`). Seitenflächen sind unten dunkler.
- Figur: vor der Runde 👨 männlich / 👩 weiblich wählbar (`lz-sex` im Gerät, wird als `sx` mitgeschickt; weiblich: kleine Brust, etwas breiteres Becken und Po, lange Haare). Auf dem T-Shirt vorn und hinten das Profilbild (eigenes kleines Textur-Shaderprogramm `lzTexProg`, ohne Bild: Farbe mit Initialen).
- Kulisse: Alpen rundherum (Höhenfeld-Ring `lzMountains`, Schnee ab ca. 1400 m), bayerische Dörfer mit Holzbalkon-Häusern, Kirche mit Zwiebelturm, weiß-blauen Maibäumen und Tannen (`lzScenery`, nur Deko).
- Handy-Kamera: rechts wischen dreht und neigt (bis fast senkrecht nach oben), ab 42 % der Bildbreite; ein neuer Finger ersetzt einen hängengebliebenen. Kein `lostpointercapture`-Abbruch: `render()` hängt das Spielbild jede Sekunde um, dabei darf der Lauf-Joystick nicht losgelassen werden.
- Handy: Spielfeld fast bildschirmfüllend (Rangliste ausgeblendet, steht im Bild), erster Fingertipp schaltet Vollbild an, wo der Browser es kann.
- Kurs (`lzCourse`, aus dem Zufallswert, auf allen Geräten gleich, Dezember 2026 umgebaut): rund 360–430 Plattformen bis 500 m. Keine Spirale mehr: der Weg schlängelt sich mit scharfen Kehren kreuz und quer (bleibt in 80 m Umkreis), jede neue Box hält 4 m Luft über und unter allen anderen (`free`). Schon unten kleine Klötze und Sprünge ab 42 % der Weite, keine Treppen mehr. Themen alle ~100 m: Stadt, Aktenarchiv, Baustelle, Wolken, Weltraumschrott, oben die „Steueroase“.
- Bewegliche Teile (`C.mov`, nicht im Kollisionsraster, `lzMovUpd` stellt sie je Teilschritt auf die Spielzeit, wer draufsteht fährt mit):
  - gelbe Gleiter (quer zum Weg, abpassen), blaue Fähren (fahren den Weg entlang über weite Lücken), rote Aufzüge (6–10 m hoch und runter). Bewegung = Sinus der Spielzeit (`lzMovOff`), auf allen Geräten gleich.
  - Gondeln (`k:'v'`, ca. alle 40 m Höhe möglich): Station A, Kabine am Seil, 22–36 m zur höheren Station B. Einsteigen, nach 0,6 s fährt sie los (`lzVehStep`), leer kommt sie nach 2,5 s zurück. Jedes Gerät fährt seine eigene Kabine; fährt ein Mitspieler oder Bot, wird unter ihm eine Kabine gemalt.
- Bots: auf beweglichen Plattformen mit Versatz, warten etwas; in der Gondel ohne Sprungbogen.
- Grafik: helle Kanten oben auf allen Plattformen, Warnstreifen und Leuchtkanten an beweglichen Teilen, Vignette am Bildrand.
- Host wählt Zeit (15/30/45/60 Min.) und Checkpoints: keine (echt hart, man fällt so tief es geht) oder alle 50 m (grüne Fahne; wer 30 m darunter fällt, startet dort neu, R = zurück).
- Steuerung PC: WASD, Leertaste, Maustaste gedrückt halten und ziehen = Kamera (auch nach oben/unten), Q/E bzw. ←/→. Handy: links ziehen = laufen, rechts ziehen = Kamera, Knopf ⤒ = springen.
- Wertung nur nach Platz: wer oben ankommt, ist vorn (nach Zeit), sonst zählt die beste Höhe (nur im Stehen gezählt). Turnier: 10/7/5/3/2/1 nach Platz wie beim Autorennen (`lzTourPts`, Bots zählen beim Platz, bekommen aber nichts).
- Schubsen (F / Knopf 👊, 1,5 s Pause): trifft den nächsten echten Spieler im Umkreis von 2,3 m. Der Schubser schreibt `ps = {to, at, x, z}` in seinen eigenen Stand, das Gerät des Getroffenen wendet den Stoß einmal an (10,5 m/s weg, 5,5 m/s hoch, kurz kaum Kontrolle). Bots kann man nicht schubsen.
- Jedes Gerät schreibt nur seinen Stand `uno.p.{id}` = `{x, y, z, yw, b, fin, ft, sx, ps, ts}` (alle 0,7 s).

### Autorennen: Münzen, neue Items, gute Grafik (Dezember 2026)
- **Grafik je Gerät** (`rc-gfx` in localStorage, Knopf „✨ Gute Grafik / ⚡ Einfache Grafik“ im Rennen und in der Einstellung). Gut (Standard): Leuchten (`UnrealBloomPass`), Vignette, Spiegel-Umgebung (`RoomEnvironment`), Schattenkarte 4096 (Handy 2048) über ±85 m, volle Baumdichte, höhere Auflösung. Einfach: ohne Leuchten/Spiegel, Schatten 1024, weniger Bäume, Auflösung 1. Zusätze liegen unter `lib/three/addons/` und laden über die Import-Map (`three` → `lib/three/three.module.js`).
- Licht: Grand Prix im Abendrot (tiefe Sonne, lange Schatten, leuchtende Laternen), Alpen am Tag, Sonne als leuchtende Scheibe; Karts mit Scheinwerfern und Rücklichtern, Laternen entlang aller Strecken.
- Strecken 20 % länger (`rad` × 1,2), 6 Reihen Geschenk-Boxen pro Runde statt 3.
- **Münzen** (`T.coins`, Reihen zu 5 alle 55 m, für alle gleich, jeder sammelt seine eigenen, kommen nach 12 s wieder), höchstens 100. Je 10 Münzen +5 km/h Höchsttempo. Getroffen werden, runterfallen oder hart gegen die Leitplanke fahren kostet 10 (`rcCoinLose`). Aus Geschenk-Boxen: Platz 1 keine, Letzter 5 (linear).
- **Items je Platz** (`rcItemOdds`): 🍄 Pilz (vorne 8 %, hinten viel), 🍌 Banane, 🟢 Grüner Panzer (prallt bis zu 3× ab, `rcShellSim`), 🔴 Roter Panzer (verfolgt den Fahrer direkt davor, als Erster geradeaus ohne Abprallen), 🔵 Blauer Panzer (Platz 1: 0 %, Platz 2: 5 %, Letzter ~40 %; fliegt hoch zum Ersten, Explosion). Rot/Blau fahren die Strecke entlang (`pg`) und treffen, wenn sie das Ziel einholen; das Ziel-Gerät prüft selbst.
- **Bots** können jetzt getroffen werden: das werfende Gerät schreibt eine Zeitstrafe `uno.bh.{bot}` (+1,6 s, Blau +2,5 s); `rcBot` rechnet mit `t − Strafe`, der Bot dreht sich kurz.

### Autorennen mit Game Engine three.js (Dezember 2026)
- Das Autorennen zeichnet jetzt mit **three.js** (r187, MIT-Lizenz) statt mit dem selbst geschriebenen WebGL. Die Dateien liegen im Repo unter `lib/three/` (`three.module.js`, `three.core.js`, `LICENSE`) und werden erst beim ersten Rennen per `import()` geladen (`rc3Load`), andere Spiele laden sie nicht.
- Geblieben sind Spielregeln, Strecken-Erzeugung (`rcTry`), Fahrphysik (`rcStep`), Items, Bots, Mehrspieler-Sync, HUD (2D-Canvas darüber) und Punkte.
- Neu gezeichnet (`rc3World`, `rc3Kart`, `rcRender`): echte Schatten (Sonne folgt dem eigenen Kart, `PCFSoftShadowMap`), ACES-Tonwerte, Nebel, Himmelsverlauf; Texturen aus Canvas (Asphalt mit Randlinien, Rasen, rot-weiße Randsteine, Kiesbett, Schachbrett, Werbetafeln, Tribünen mit Publikum); Karts mit Fahrer (Helm in Spielerfarbe, lenkbare Vorderräder, drehende Räder, Turbo-Flammen), Namensschilder über anderen Karts, drehende ★-Item-Boxen, Bananen und Panzer als 3D-Modelle, Drift-Rauch und Funken, Hüpfer beim Drift-Start, Sichtfeld weitet sich bei Tempo und Boost.
- Karten: Grand Prix mit Riesenpilzen, Blumen und Bäumen; Alpen mit Tannen (Schneespitzen), Holzhütten, Leitplanken und Schneestangen; Regenbogen-Weltraum mit leuchtender Regenbogen-Fahrbahn, Sternen, Planeten (einer mit Ring) und Felsbrocken. Viele gleiche Teile als `InstancedMesh`.
- Handy: kleinere Schattenkarte, geringere Auflösung, weniger Bäume.

### Autorennen wie Mario Kart (Dezember 2026)
- Strecken etwa halb so lang wie früher (ca. 3,2–4,5 km statt 6–8 km) und deutlich breiter (Grand Prix und Regenbogen `hw` 8,9, Alpen 7,35). Hügel flacher.
- Item-Knopf am Handy reagiert auf `pointerdown` (nicht `click`), damit man gleichzeitig lenken und ein Item benutzen kann.
- Item-Boxen: 3 Reihen zu je 4 bunten Würfeln pro Runde (`T.boxes`), kommen nach 2,5 s wieder. Durchfahren gibt nach kurzem Würfeln 🍄 Turbo-Pilz, 🍌 Banane oder 🟢 Panzer (`rcItemRoll`; wer hinten liegt, bekommt öfter den Pilz). Man kann 2 Items gleichzeitig tragen (`rcc.items`); das Item-Feld oben Mitte zeigt beide, das gelb umrandete wird zuerst benutzt. Benutzen mit Leertaste/E oder dem 🎁-Knopf am Handy (`rcUse`).
- Bananen und Panzer liegen im Raum unter `uno.it.<id>` (`rcNorm` liest `it`). Panzer fliegen 3,5 s geradeaus (70 m/s) und verschwinden neben der Strecke. Jedes Gerät prüft nur das eigene Auto (`rcItemsStep`): Treffer = 1,3 s Schleudern, Item wird gelöscht. Bots benutzen keine Items und werden nicht getroffen.
- Keine Turbo-Felder mehr (auch nicht im Regenbogen); Tempo-Schub gibt es nur noch über den 🍄 Pilz und den Mini-Turbo beim Drift (blaue Funken ab 0,8 s, orange ab 1,8 s).

### Autorennen: Grafik (Dezember 2026)
- Autos (`rcCarMesh`): feinere Karosserie mit ausgestellten Kotflügeln, Glaskanzel, Fahrerhelm, Hutzen, Türfugen, Startnummer-Feld, Schweller, Auspuff, Heckflügel. Lack mit Glanz und Himmelsspiegelung (Shader-Modus `uTex 11`), Scheinwerfer und Rücklichter leuchten (eigenes Mesh). Räder (`rcWheelMesh`): runder, Felge mit 5 Speichen.
- Strecke: Kisten bekommen je nach Farbe Holz-, Metall- oder Putz-Oberfläche (`route` in `rcScene`). Berge rundherum als Höhenfeld mit Wald, Fels und Schnee (`rcMountains`, in den Alpen höher). Wolken. Sichtweite 9 km.


## WARUM BIST DU SO GROß?! (Snake, Raum-Spiel)
- **Spiel:** klassisches Snake auf 18 × 18 Feldern, aber es liegen **immer 5 Äpfel** auf dem Feld. Wird einer gefressen, kommt sofort ein neuer auf ein zufälliges freies Feld. Wand oder eigener Körper = raus. Jeder Apfel macht die Schlange 1 länger (Start: Länge 3).
- **Steuerung:** Pfeiltasten oder WASD; am Handy auf dem Feld wischen oder die Pfeilknöpfe. Bis zu 3 Richtungswechsel werden vorgemerkt, Umdrehen ist nicht möglich.
- **Einstellungen (Host):** Tempo fest 125 ms pro Schritt (keine Auswahl); Dauer „Bis alle raus sind“ (Standard), 2, 3 oder 5 Minuten. Bots spielen nicht mit.
- **Jeder für sich:** Alle spielen gleichzeitig auf dem eigenen Feld. Der Ablauf ist pro Spieler festgelegt (`snSeed` aus Spiel-Startwert + Spieler-ID, `snStep`); gespeichert wird in `uno.p.<Spieler>` nur `k` (Schritte), `mv` (Richtungswechsel „Schritt+Richtung“), `dead`/`dk` und `len`, etwa alle 0,7 s. Alle anderen spielen das auf ihrem Gerät nach (`snView`) und sehen jede Schlange flüssig, etwa eine halbe Sekunde verzögert.
- **Flüssig:** Gezeichnet wird mit jedem Bildschirmbild (60 Bilder/s); zwischen zwei Schritten gleitet der Kopf schon ins nächste Feld und der Schwanz rückt nach (bei den eigenen und den zugeschauten Schlangen). Eingehende Spielstände der anderen bauen die Seite nicht neu auf (`fastGameKey`), nur Raus, Ende oder Pause.
- **Aufprall:** Würde der nächste Schritt gegen die Wand oder in den eigenen Körper gehen, gleitet der Kopf nicht weiter (kein Durchrutschen). Beim Aufprall schüttelt die Schlange 0,8 s den Kopf (`SN_SHAKE`), mit rotem Aufblitzen, X-Augen und kreisenden Sternchen; erst danach kommt „Raus!“. Nach dem letzten Aufprall wartet der Host noch 1,8 s, bevor er das Spiel beendet.
- **Zuschauen:** Unten stehen kleine Felder aller anderen. Wer raus ist (oder nur zuschaut), sieht groß die längste noch lebende Schlange und kann durch Tippen auf ein kleines Feld wählen, wem er zuschaut.
- **Ende und Wertung:** wenn alle raus sind (wer 30 s nichts mehr schickt, zählt als raus) oder die Zeit um ist. Längste Schlange gewinnt, bei Gleichstand wer länger gelebt hat. Platz 1–3 bekommen 3/2/1 Punkte (ab 2 Spielern, nur mit mindestens einem Apfel). **Turnier:** 10/7/5/3/2/1 nach Platz, ohne Apfel 0.

## Battle Royale (Raum-Spiel, 3D, bis 20 Teilnehmer)
- **Noch in Arbeit:** Die Kachel in der Spielauswahl sieht vorerst nur der Admin (`S.admin`), nur er kann es auswählen.
- **Ablauf:** Alle sitzen in einem Raumschiff (eigenes Design: langer, flacher Rumpf, Pfeilflügel, zwei Triebwerke mit blauer Glut), das in ca. 43 s quer über die Insel fliegt. Abspringen mit Leertaste/⤒ (am Ende der Route automatisch), im freien Fall lenken, ab 55 m über dem Boden öffnet sich der Gleiter. Dann Waffen und Heilung suchen, kämpfen, wer zuletzt übrig ist, gewinnt.
- **Modus (Host):** „Normal“ = echte Spieler + Bots, zusammen immer 20 (IDs `brb_0…`, eigene Namen, rechnet der Host); „Nur Spieler“ = keine Bots. Die Raum-Bots spielen nicht mit.
- **Karte (überarbeitet):** Insel 10 % größer (`BR_MAP` 452). 3 Berge (40–68 m, Schnee ab 46 m, Fels an Hängen), 3 Seen mit Sandufern, bis zu 3 Flüsse (aus Seen bzw. vom Bergfuß in Schlangenlinien zum Meer), Holzbrücken mit Geländer wo Feldwege Flüsse kreuzen, 10 Orte (neu: Seeblick, Waldheim; Dörfer mit bis zu 13 Häusern), 24 einzelne Hütten, ca. 500 Bäume. **Fliegende Insel** ca. 78 m über dem Boden mit Haus, Bäumen und 3 goldenen Waffen; daneben ein **Aufwind** (leuchtender Ring mit Lichtsäule): hineinlaufen, man schwebt hoch und gleitet auf die Insel (`brInLift`). Auf der Karte als ☁️.
- **Karte (`brMap`, aus seed):** Insel (Höhenraster 601 × 601 zu 2 m, Rauschen mit Küste), 8 Orte (Pixelhausen, Turnierstadt, Sonnenhain, Darkime-Dorf = Häuser; Bot-Fabrik = Hallen und Container; Glitch-Hafen = Container und Hütten; Mühlental = Scheunen und Heuballen; Steinbruch = Felsen und Hütten), 14 einzelne Hütten, ca. 430 Bäume, 90 Felsen, Büsche. Häuser: 4 Wände mit Tür, Fenster, Dach, Beute innen. Kollision: achsenparallele Kisten in 10-m-Rasterzellen (`C.near`), Laufen wie beim Kletterspiel (`brPhys`, Stufen bis 0,5 m).
- **Beute:** ca. 170 Stück, 56 % Waffen (Pistole, MP, Sturmgewehr, Schrotflinte, Sniper in 5 Seltenheiten grau/grün/blau/lila/gold mit 1,00–1,27 × Schaden), sonst Heilung (🩹 Verband +20 bis 75, 🛡️ Schildtrank +50 Schild, 💊 Medikit voll). Waffen leuchten mit einer Lichtsäule in Seltenheitsfarbe. 3 Waffenplätze (voll = tauschen), Heilung wird beim Drüberlaufen eingesammelt. Munition unbegrenzt, nur Magazin + Nachladen. Kopftreffer × 1,5 (Sniper × 2).
- **Sturm (`brStormAt`):** 6 Stufen (warten 70/45/35/30/25/20 s, zuziehen 45/35/30/25/20/20 s; Radius 560 → 300 → 170 → 95 → 50 → 22 → 0 m; Schaden 1/2/4/6/8/12 pro Sekunde, direkt aufs Leben). Jeder neue Kreis liegt im alten. Insgesamt ca. 6,8 Minuten.
- **Schaden über das Netz:** Jeder schreibt in `p.<ich>.dmg` seinen Gesamtschaden je Opfer; das Opfer zieht sich den Zuwachs selbst ab (Bots: der Host; Bots an Spielern stehen in `bd.<Opfer>.<Bot>`). Getroffen wird, was der Schütze auf seinem Bildschirm sieht. Ausgeschieden: `dead`, `dt` (Zeitpunkt), `by` (wer oder 'storm'); Eliminierungen werden daraus gezählt. Wer 25 s nichts schickt, zählt als raus.
- **Bots (`brBotsStep`, 10 Mal pro Sekunde beim Host):** Absprung zu zufälliger Zeit, Landung meist in einem Ort; suchen Waffen (bei Beute im Haus erst zur Tür), weichen dem Sturm aus, kämpfen mit Sichtlinie und Reaktionszeit, Trefferchance sinkt mit der Entfernung; heilen sich in Ruhe; Umweg bei Festhängen.
- **Steuerung PC:** ins Bild klicken (Maus wird festgehalten, Esc gibt sie frei), WASD, Leertaste, linke Maustaste schießen, rechte zielen (Sniper mit Zielfernrohr), R, E, 1–3, 4–6, Mausrad. **Handy:** links Joystick, rechts umschauen, Knöpfe 🔥 (Halten und Ziehen zielt weiter), 🎯, ⤒, 🔄, ✋; Waffen/Heilung unten antippen; leichte Zielhilfe.
- **Anzeige:** Karte mit Sturm (gestrichelt = nächster Kreis), Flugroute, Orte; Übrige und Eliminierungen; Leben/Schild; Meldungen; Schadenszahlen; Namen über Köpfen; nach dem Ausscheiden zuschauen (erst dem, der dich erwischt hat).
- **Wertung:** Platz = Reihenfolge des Ausscheidens. Platz 1–3 bekommen 3/2/1 Punkte (nur echte Spieler). **Turnier:** 10/7/5/3/2/1 nach Platz + 1 pro Eliminierung.
- **Grafik (überarbeitet):** eigener 3D-Baukasten (`brGrid`, `brEll`, `brLathe`, `brBox`, `brSlab`, `brQuad`) für runde Formen statt Klötzen. Laubbäume aus mehreren Blätterkugeln, Tannen mit Stufen, unregelmäßige Felsen und Büsche, Wolken; Häuser mit Sockel, Eckbalken, Fenstern mit Rahmen, Sprossen und Läden, Türrahmen mit offener Tür und Satteldach (Hallen: Flachdach mit Brüstung); Feldwege zwischen den Orten, gepflasterte Ortsmitten; durchsichtiges Wasser; Shader 12 (Wiese mit Flecken, Fels an Hängen) und 13 (wirbelnde Sturmwand, erst ab der ersten Verkleinerung, nah kräftiger). Figuren mit Kopf, Haaren, Augen, Rumpf (Frauen mit Brust und etwas breiterem Becken), Armen mit Ellbogen, Beinen und Schuhen; Hautton, Haar- und Hosenfarbe je Spieler; Waffe in der rechten Hand, linke Hand stützt; Fall- und Gleiterhaltung; Schatten. Raumschiff mit glattem Rumpf, Glaskuppel, Pfeilflügeln, Triebwerken und Leitwerk. Gleiter als gebogener Schirm mit Leinen. Beute mit leuchtendem Ring am Boden.
- **Optik (2. Runde):** eigenes Licht nur für Battle Royale (`uStyle` im Shader: weichere Schattierung, Himmelslicht, Randlicht, kräftigere Farben), Gras-Büschel mit Blumen nahe der Kamera (40-m-Felder, `brGrassCell`, werden nach und nach gebaut), weiche Schatten unter Bäumen, Häusern und Wahrzeichen, Sonne (Shader 14 ohne Nebel), ferne Inseln am Horizont, leichte Vignette. Wahrzeichen: Kirche mit Turm und Uhr im ersten Dorf, rot-weißer Leuchtturm mit leuchtender Laterne am Hafen, Windmühle mit sich drehenden Flügeln auf dem Hof. Dörfer mit Laternen (leuchten, Gruppe 15), Bänken am Platz und weißen Gartenzäunen. Satteldächer sind begehbar (drei Stufen als Kollision).
- **Laufen:** Beine mit Knie (Oberschenkel + Unterschenkel), Laufanimation abhängig vom Tempo (`brDrawChar`, amp 0–1): Beine schwingen, Knie beugen sich beim Vorschwingen, Körper wippt und beugt sich vor, Arme schwingen mit Ellbogen (mit Waffe bleiben sie am Gewehr), im Stehen leichtes Atmen. Schrittgeräusche bei jedem Aufsetzen, eigene und die der anderen bis 30 m (leiser mit Abstand), im Wasser Plätschern.
- **Kollision:** auch Gartenzäune (zum Drüberspringen niedrig), Bänke, offene Türen, Brückengeländer und der Brunnen. Hausschatten entfernt (lagen als grauer Fleck auf dem Dach), Baumschatten liegen am Stammfuß.
- **Karte (Anzeige):** oben rechts, folgt dem Spieler (Norden oben) und zeigt 40 m Umkreis mit Häusern (Dachfarbe, First), Mauern/Zäunen, Bäumen, Felsen, Aufwind, Sturm (dunkellila), nächster Zone (gestrichelt) und einer Linie dorthin, wenn man draußen ist. Grundbild `brMapImg` (2 m pro Pixel, Hangschattierung). **Taste M** oder Karte antippen: große Karte der ganzen Insel mit Orten, Sturm, Flugroute, fliegender Insel, Leuchtturm/Windmühle und dir; nochmal M/antippen schließt.
- **Zielen (wie Fortnite):** Kamera rückt über die rechte Schulter näher und zoomt leicht (`BR_ZOOM`: Pistole/MP 0,86, Sturmgewehr 0,72, Schrotflinte 0,95), Fadenkreuz wird enger. Nur die Sniper hat ein Zielfernrohr (Ich-Ansicht mit Fadenkreuz, 0,22). Maus/Finger beim Zielen entsprechend feiner.
- **Wasserrand:** Tiefenbereich 0,3–3200 m statt 0,15–6000 m und Gelände am Ufer nicht mehr fast genau auf Wasserhöhe gezeichnet (±0,35 m) – kein Flackern mehr.
- **Hänge:** Beim Hinunterlaufen bleibt man am Boden (bis 0,7 m tiefer wird angeglichen), dadurch läuft die Laufanimation durch. Sturm dunkler lila. Handy: Waffen und Leben unten links, Karte oben rechts.
- **Absprung:** Spätestens wenn das Schiff die Insel wieder verlässt (`C.ship.tOut`), springen alle automatisch; im ersten Sturmkreis gibt es noch keinen Sturmschaden.
- **Leistung:** Seite wird während des Spiels nur bei Start/Ende/Pause neu aufgebaut (`fastGameKey`); Spieler schreiben alle 0,35 s, der Host die Bots alle 0,45 s.

## Als App auf dem Handy (Dezember 2026)
- `manifest.json` + `icon-192.png`/`icon-512.png` (Pixel-Münze aus `og.png`) machen die Seite in Chrome installierbar (`display: standalone`, `launch_handler: navigate-existing`).
- Installiert öffnet Chrome Darkime im eigenen App-Fenster und nutzt es wieder, statt bei jedem Öffnen (Startbildschirm, Link aus ntfy-Nachricht) einen neuen Tab anzulegen.
- Alte Startbildschirm-Verknüpfungen (vor dem Manifest angelegt) bleiben normale Tabs: löschen und neu über Chrome-Menü > „App installieren“ hinzufügen.

## Handy: Chat im Pause-Knopf, Bowling-Zielen (Dezember 2026)
- Auf Touch-Geräten (`hover:none`) ist der Chat-Knopf während eines Raum-Spiels ausgeblendet. Tippen auf den Pause-Knopf öffnet eine kleine Auswahl „💬 Chat“ / „⏸ Pause“ (`pzMenu`, `pz-chat`, `pz-go`); ungelesene Nachrichten stehen als rote Zahl am Pause-Knopf (`pzChatN`). Am PC pausiert der Knopf weiter direkt.
- Bowling: Die Wurfrichtung folgt dem Ziehen jetzt stufenlos; die tote Zone (±6° zählte als gerade) ist weg.

## Versteckspiel (Prop Hunt, 3D, Dezember 2026)
- Raum-Spiel `kind:'ph'`, Daten in `uno` mit `g:'ph'`. Vorerst nur für Admins (Auswahl-Knopf und `room-kind` wie Battle Royale gesperrt). Gleiche WebGL-Technik wie Klettern/Autorennen (`flGL`, `flBoxes`, `lzBody` für die Sucher-Figur).
- Host stellt ein (`phNormCfg`): Karte (`haus` Haus, `markt` Supermarkt, `park` Spielplatz & Park), Sucher (`one` 1 Sucher / `join` Gefundene suchen mit), Finden (`tap` Antippen, falsch = 3 s Pause / `shoot` Schießen, 100 Leben, falsch = −10), Bots (`hide` nur verstecken / `all` dürfen auch suchen), Suchzeit 3/5/7 Min.
- Ablauf: 4 s Vorlauf, 30 s verstecken (in der Admin-Lobby nur 10 s zum schnellen Testen, `uno.hide`), Sucher sieht schwarz, dann suchen. Sucher wird zufällig gewählt (nicht derselbe wie letzte Runde).
- Karten (`PH_MAPS`, Dezember 2026 neu gebaut, deutlich größer): jede Karte ist eine `build`-Funktion mit dem Baukasten `phBuilder` (Wände mit Türen und Fenstern, Decken, Satteldächer mit Giebeln, Böden, Deko, Deckenlampen, Gegenstände `[Art, x, z, Viertel-Drehung]`).
  - Haus mit Garten (60 × 46 m): Flur, Wohnzimmer, Küche, Bad, Kinder-, Schlaf- und Arbeitszimmer, Garage mit Auto, Terrasse, Garten mit Zaun.
  - Supermarkt (64 × 56 m): Halle mit Glasfront und Decke, Regalgänge, Kassen, Obst, Kühlung, Lager, Pausenraum, Kühlraum, Parkplatz.
  - Park & Spielplatz (80 × 60 m): Teich mit Enten, Brunnen, Spielplatz, Pavillon, Kiosk, Toilettenhaus, Geräteschuppen.
  - Kästen, die unter 1,6 m beginnen, versperren den Weg (`C.block`); alle (auch Decken und Dächer) halten Kamera und Suchstrahl auf. Gegenstands-Arten in `PH_T`.
- Bot-Wegenetz: Raster alle 2 m plus Punkte in/vor/hinter jeder Tür (`B.doors`); Bot-Sucher laufen per Breitensuche zu zufälligen Zielen.
- Verwandeln (E / 🔄): in den Gegenstand, auf den man schaut (bis 5 m), sonst den nächsten in 3 m.
- Suchen: kurzer Klick/Tipp (rechts) schickt einen Strahl durch den Bildpunkt (`phRay`, `phHitBox`), bis 8 m. Treffer schreibt `uno.f.{id} = {by, at}`.
- Bots: Verstecker stellen sich neben einen gleichen Gegenstand (`phBotHide`). Bot-Sucher laufen ein Wegenetz ab (`nav`, verbunden nur ohne Hindernis dazwischen, `phBotWalk`); der Host entscheidet in `phHostTick`, ob sie jemanden in 2,4 m finden (15/30/50 % je Prüfung nach Stufe).
- Punkte (`phRank`): nicht gefunden 10, sonst bis 6 nach Versteckzeit; Sucher 4 je Fund (max. 10); Sieger-Team +2. Turnier zahlt diese Punkte, Raum-Bestenliste wie üblich Platz 1–3.
- Grafik (Dezember 2026): runde Teile über `phAddPart` (Form im 8. Feld eines Teils: `cy`/`cx`/`cz` Zylinder, `co` Kegel, `s` Kugel/Ellipsoid). Räder, Bälle, Baumkronen, Büsche, Laternen, Mülleimer, Hydranten, Enten, Teddys, Zwerge, Obst usw. sind rund (`PH_T` wird nach dem Anlegen mit runden Fassungen überschrieben). Weiches Licht mit Himmels- und Randlicht (`uStyle` 1), durchscheinende Schatten unter allen Gegenständen und Spielern, Glas in allen Fenstern, runder Brunnen, runde Säulen und Pfosten, runde Hügel im Hintergrund. Die Kamera bleibt aus Baumkronen raus.

### Autorennen: Stern, Blick nach hinten, ruhigere Sonne (Dezember 2026)
- **⭐ Stern** als neues Item: 10 s unverwundbar (keine Treffer, kein Münzverlust) und +25 km/h, Kart blinkt bunt (auch bei den anderen). Chancen wie beim blauen Panzer: Platz 1 nie, hinten öfter.
- **F halten** (Handy: 👀-Knopf) = nach hinten schauen. Banane, grüner und roter Panzer fliegen dann nach hinten, der rote ohne Ziel geradeaus. Blauer Panzer fliegt immer nach vorn, Pilz und Stern wirken normal. R bleibt Zurücksetzen.
- Sonne/Licht etwas schwächer, Berge stehen jetzt auf dem Boden (Boden reicht bis an die Berge, Berge wachsen aus dem Gelände).
- Münzen: Reihen zu 4 statt 5 (20 % weniger); der Münz-Klang kommt auch bei 100 Münzen.

### Autorennen: schnellere Panzer, größere Strecken (Dezember 2026)
- Berge schwebten: die Dreiecke des Bergrings zeigten nach unten und waren von oben unsichtbar (man sah den Himmel darunter). Reihenfolge umgedreht.
- Panzer schneller (grün/rot ohne Ziel 115 m/s, rot 120, blau 135), damit man die eigenen nicht mehr einholt; Treffer prüfen die Strecke der letzten 0,05 s.
- Strecken 20 % größer (rad ×1,2).
- Item-Kästchen: Panzer werden gezeichnet (`rcIcon`) statt als farbige Kugeln.
- Gute und einfache Grafik haben jetzt dieselbe Karte (gleich viele Bäume).

### Autorennen: Kanalisation, Tunnel, Dörfer, 150 km/h (Dezember 2026)
- Höchsttempo ohne Münzen 150 km/h (`RC_VMAX`), Bots, Rasen, Windschatten, Pilz und Drift-Boost im gleichen Verhältnis kleiner. Drift bremst etwas mehr.
- Grafik fest: PC immer gute Grafik, Handy immer einfache (`rcHi = !isTouch()`), keine Auswahl mehr. Gute Grafik heller (Sonne und Himmelslicht ×1,3, Belichtung ×1,12).
- Strecken nochmal 10 % größer.
- `T.tun`: je Strecke eine Kanalisation (440 m, Straße 12 m tiefer, 300 m Röhre aus Ziegeln mit grünem Licht und Wasserrinnen) und ein Tunnel (240 m, Beton, warmes Licht), jeweils unter einem Hügel mit Stirnwand und Schild; im Weltraum leuchtende Röhren (Wurmloch, Sternentunnel). In Röhren immer Wände. Minikarte gestrichelt.
- Neben der Strecke: Grand Prix Dörfer (bunte Häuser mit Fenstern, Satteldach, Schornstein), Windräder (drehen sich), Heuballen; Alpen Kühe und eine Kirche mit Zwiebelturm. `gY` = Höhe genau auf dem gezeichneten Boden.

### Autorennen: Brückenschleife, lange Kanalisation, 170 km/h (Dezember 2026)
- Höchsttempo ohne Münzen 170 km/h (Bots, Rasen, Windschatten ab 115 km/h, Pilz, Drift-Boost im gleichen Verhältnis).
- Kanalisation 2,5 × so lang: 890 m Abschnitt, 750 m Röhre (passt das nirgends: 640 bzw. 440 m).
- Brückenschleife (`T.xing = {i1, i2}`): zwischen zwei Haarnadeln fährt man geradeaus weiter, macht eine 270°-Schleife nach außen (Radius 70 m, Alpen 60 m) und unterquert dann fast rechtwinklig den eigenen Anfang. Oben mindestens 9,5 m höher (je 150 m sanfte Rampe). `q.yg` = Geländehöhe (an der Brücke auf Höhe der unteren Straße); Brücke mit Unterseite, Kante und Seitenwänden bis zum Boden, offen über der unteren Straße.
- Suchen nach dem nächsten Streckenpunkt starten jetzt an der gefahrenen Strecke (`rcIdx`), damit oben und unten nicht verwechselt werden; Zusammenstöße, Windschatten und Item-Treffer nur bei ähnlicher Höhe (unter 3 m).

### Autorennen: Brücke in der Rundenmitte, Mini-Turbo-Farben (Dezember 2026)
- Start wird so gewählt, dass die Brückenkreuzung bei 40–60 % der Runde liegt (nicht mehr direkt nach dem Start).
- Brücke: Strecken, bei denen ein erhöhtes Stück weniger als 6 m über einer anderen Straße liegt, werden verworfen; die Brückenkante ragt nicht mehr über die Fahrbahn (kein „Huckel“).
- Hügel-Tunnel 15 % länger (276 m Abschnitt); die Kanalisation heißt jetzt „Tunnel“ (Länge bleibt).
- Mini-Turbo: 2 s lang +10 km/h Höchsttempo (Super-Mini-Turbo 3 s), Turbo-Flammen solange. Beim Driften leuchten die Hinterräder blau (Mini-Turbo bereit) bzw. orange (Super), Funken größer.

### Autorennen: mehr Rasen, Pilz auf Rasen, weniger Tunnel-Lichter und Münzen (Dezember 2026)
- Mehr Rasen zwischen Straße und Mauer: Grand Prix Mauer bei 21 m statt 17 m von der Mitte, Alpen 14 m statt 11 m.
- Solange der Pilz-Turbo wirkt (1,5 s), bremst der Rasen nicht.
- Tunnel: nur noch jedes zweite Deckenlicht.
- Münzen: Reihen zu 3 mit 6 m Abstand, nur noch alle 110 m (jede zweite Reihe weg), abwechselnd links und rechts auf der Fahrbahn.
- Fahrbahn 10 % breiter (Grand Prix/Weltraum 9,8 m, Alpen 8,1 m halbe Breite); Tunnel nur noch jedes vierte Deckenlicht (1 von 8 Abschnitten à 6 m).

### Versteckspiel mit three.js und drei neuen Karten (Dezember 2026)
- Bild jetzt mit three.js wie das Autorennen (`ph3Mats`, `ph3Geo`, `ph3World`, `ph3Person`, `ph3Setup`, `phRender`): echte Schatten, Texturen (Holz, Fliesen, Teppich, Rasen, Hecke, Asphalt), Lampen leuchten wirklich (die nächsten Deckenlampen als Punktlichter), am PC Leuchten (Bloom) und Umgebungslicht. PC gute, Handy einfache Grafik. Spiellogik (Suchen, Verwandeln, Bots, Wegenetz) unverändert.
- Echte Gegenstände und Verwandelte haben dasselbe Material, damit man sie nicht unterscheiden kann. Sucher sind runde Figuren mit Namensschild; ist die Kamera ganz nah, wird die eigene Figur ausgeblendet. Zu eng hinter einem Gegenstand geht die Kamera nach oben statt hinein.
- Karten neu und verschieden aufgebaut: 🏠 Villa (nur drinnen: 13 Zimmer an Fluren, Bibliothek mit Regalreihen, Kamin, Treppe), 🛒 Supermarkt (nur drinnen: 7 lange Regalgänge, Kassen, Kühlung, Frischetheke, hinten Lager, Pausenraum, Kühlraum), 🌳 Park (nur draußen: Heckenlabyrinth mit Durchgängen fürs Bot-Wegenetz, Teich, Wald mit Hochsitz, Spielplatz, Picknickwiese). Neue Gegenstände: Billardtisch, Tischkicker, Standuhr, Frischetheke, Baumstamm, Holzstapel.

### Versteckspiel: Pfeifen, Punkte, 7 Gegenstände, Notizbuch (Dezember 2026)
- Villa ohne Treppe (es gibt kein Obergeschoss), Zimmer logischer: Elternschlafzimmer mit Ankleide (nur von dort erreichbar), Bad, zwei getrennte Kinderzimmer, Waschküche neben der Küche.
- `phTypes(M)`: 7 Gegenstände pro Runde (aus dem Zufallswert, bei allen gleich, bevorzugt solche, die mindestens zweimal auf der Karte stehen). Nur in diese kann man sich verwandeln (Auswahl unten im Bild, PC 1–7, E nur für diese); Bots verstecken sich auch nur als diese. Vorschaubilder mit dem gleichen Renderer (`ph3Thumbs`).
- Pfeifen: Verstecker pfeifen ab Suchbeginn alle 30 s von selbst, selbst mit F/🎵 (alle 4 s). Zähler `p.wh`, Bots nach Plan; man hört es je nach Abstand laut und von links/rechts, auf dem Bild erscheint kurz 🎵 (oder ein Pfeil am Rand).
- Notizbuch (N/📓): zeigt dem Sucher 5 s die 7 Gegenstände, danach 30 s warten.
- Punkte: Verstecker 1 je 5 s unentdeckt (ab Suchbeginn) + 10 je Sekunde im Blick eines Suchers (`phSeen`: ±49°, bis 28 m, nichts dazwischen; Menschen zählen selbst `p.vw`, Bots der Host `uno.bv`), Sucher 150 je Fund. Rangliste nach Punkten; Turnier bekommt nach Platz 10/7/5/3/2/1.
- Werkzeug-Knöpfe lösen beim Drücken aus (`data-pact`), weil das Bild oft neu aufgebaut wird.
- Augen-zu-Zeit des Suchers ganz schwarz. Pfiffe als Raumklang (WebAudio-Panner mit HRTF, vorne/hinten/links/rechts relativ zur Blickrichtung) plus kurzer Text mit grober Richtung; keine Note mehr am Gegenstand.
- Villa neu eingerichtet: im Wohnzimmer eine Sitzgruppe (ein Sofa, zwei Sessel, Couchtisch) vor Kamin und einem Fernseher; Spielzimmer Sofa vor dem Fernseher; Flur und Halle nur an den Wänden; keine doppelten Garderoben/Sessel/Sofas mehr. Zusätzliche gleiche Gegenstände im Spiel sind versteckte Spieler.

### Versteckspiel: echter Raumklang, Rufen, Drehen (Dezember 2026)
- Ton-Modul `pha*`: Hörer = Kamera (`actx.listener` Position + Blickrichtung je Bild), jeder Ton eine Quelle (`PannerNode`, HRTF, inverse Abstandsdämpfung) an seiner Stelle in der Welt. Wände dazwischen (`phaWalls`) machen ihn leiser und dumpf (Tiefpass). Hall je Karte (Faltungshall aus Rauschen), leiser Grundton (Wind/Kühlung/Raum). Kein Text mehr für die Richtung.
- Geräusche: fünf verschiedene Pfiffe (jeder Spieler seinen), Schritte der Sucher, Schaben bewegter Gegenstände (auch der eigenen, leise), echte Standuhren ticken, im Park Vögel in den Bäumen.
- Pfiffe: alle 30 s, letzte Minute alle 15 s (`phAutoN`, je Spieler versetzt); selbst pfeifen alle 6 s, +3 Punkte (`p.wm`). Sucher kann alle 45 s rufen (G/📢, `uno.call`) – alle Verstecker pfeifen sofort.
- Gegenstände drehen sich nicht mehr beim Laufen; R/↻ dreht um 90°, Verwandeln per Anschauen übernimmt die Drehung des Vorbilds.

### Versteckspiel: Runden (Dezember 2026)
- Neue Einstellung **Runden**: 1 Runde, 3 Runden oder „Jeder sucht einmal“.
- Nach jeder Runde zeigt der Endbildschirm Rundenpunkte und den Zwischenstand; nach 9 s startet automatisch die nächste Runde mit einem anderen Sucher (der Host kann auch sofort weiter oder das Spiel beenden).
- Lobby-Punkte und Turnierpunkte werden erst nach der letzten Runde aus der Gesamtwertung vergeben.
- Wird jemand gefunden, hören alle an genau dieser Stelle ein kurzes 3D-„Ertappt“-Signal.
