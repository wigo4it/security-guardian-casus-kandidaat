# Casus Security Guardian

Bij een gemeentelijke dienstverlener is een succesvolle applicatie-aanmelding vanaf een onbekend IP-adres gemeld. Onderzoek wat er is gebeurd en adviseer over de opvolging. De organisatie, personen en gegevens in deze casus zijn fictief.

Alles wat je voor de opdracht nodig hebt staat in deze README. Je startinstructies geven je de link naar de Azure Data Explorer (ADX) database, de tijd, wie je kunt bellen en hoe je inlevert.

## Opdracht

1. Onderzoek de oorzaak en mogelijke impact van dit incident. Onderscheid bewijs, aannames en ontbrekende informatie.
2. Beschrijf welke acties je bij dit incident zou nemen, in welke volgorde en waarom. Leg uit hoe je zou beoordelen of er mogelijk gegevens zijn geraakt.
3. Schrijf in Azure Data Explorer een KQL-detectieregel die een incident als dit voortaan automatisch meldt, en laat zien dat hij werkt (zie [Detectieregel](#detectieregel)).
4. Stel een proactieve maatregel voor die herhaling van zo'n incident voorkomt. Leg uit wie zo'n maatregel zou moeten implementeren, waar je dat op baseert en hoe je controleert of de maatregel werkt.

Licht toe wat je hebt kunnen onderzoeken binnen de tijd, en wat je hebt laten liggen.

## Beginnen

1. Lees de [incidentmelding](onderzoek/melding.json).
2. Gebruik de [omgevingsgegevens](onderzoek/omgeving.json) om applicaties en bekende bronadressen te herkennen.
3. Open je database in Azure Data Explorer en voer `.show tables` uit. Je ziet de vier tabellen hieronder.

## Wat je hebt

| Waar | Wat |
|---|---|
| Je database in Azure Data Explorer | De logs, in vier tabellen. Hier doe je het onderzoek en bouw je de regel. |
| [`onderzoek/`](onderzoek/) | De melding, de omgevingsgegevens en onder `artifacts/<artifact-id>/` de diagnostic logs die de pipeline heeft bewaard. |
| [`app/`](app/), [`scripts/`](scripts/), [`config/`](config/), [`.github/workflows/`](.github/workflows/) | De broncode van de applicatie en van de pipeline die de artifacts maakt. Lees die om te begrijpen hoe een artifact ontstaat. Je hoeft niets te draaien. |
| [`Dockerfile`](Dockerfile) | Hoe de applicatie als container wordt gebouwd. |
| [`docs/eigenaarschap.md`](docs/eigenaarschap.md) | Welk team welk onderdeel beheert. |

Een credential in de broncode of configuratie is een oefenwaarde. Die werkt nergens.

## Databronnen

Alle tijden zijn UTC.

| Tabel | Inhoud |
|---|---|
| `PipelineRuns` | Pipeline-uitvoeringen, met onder meer repository, branch, commit en uitkomst. |
| `PipelineArtifacts` | Bestanden die de pipeline heeft gepubliceerd, met `RunId` en `ArtifactId`. |
| `ArtifactDownloads` | Geregistreerde downloadpogingen, met artifact-ID, bronadres en resultaat. |
| `ServicePrincipalSignIns` | Aanmeldpogingen van applicaties, met applicatie-ID, sleutel-ID, bronadres en resultaat. |

`RunId` koppelt een pipeline-uitvoering aan de gepubliceerde bestanden. Met `ArtifactId` vind je de downloads en de bijbehorende map onder `onderzoek/artifacts/`.

De download- en aanmeldlogs zijn vereenvoudigd. Een geslaagde aanmelding laat zien dat authenticatie is gelukt, niet wat de applicatie daarna deed. Voor uitspraken over API-gebruik of geraakte gegevens heb je aanvullend bewijs nodig. Behandel wat ontbreekt als een onderzoeksvraag.

## Detectieregel

Stel dat je wilt dat een incident zoals dit voortaan automatisch een melding geeft. Schrijf daarvoor een detectieregel in KQL op de data in je database.

Laat zien hoe jouw KQL-detectieregel verdachte activiteit meldt (true positive). Laat ook zien hoe je ervoor zorgt dat false positives zoveel mogelijk worden beperkt. Geef ten slotte aan waar jouw regel tekort kan schieten (false negatives, false positives en dergelijke).

De regel hoeft niet perfect te zijn. Belangrijk is dat je weet wat hij wel en niet aantoont, en waar hij nog beter kan.

Zet je regel in één blok dat je in ADX in zijn geheel kunt plakken en uitvoeren.

## Inleveren

Lever twee bestanden in:

- **Een PDF** met je analyse van maximaal twee pagina's. Beschrijf daarnaast, buiten die twee pagina's, of en hoe je AI hebt gebruikt en hoe je de uitkomsten hebt gecontroleerd.
- **Je KQL-regel als `.kql`- of `.txt`-bestand**, met bovenaan als commentaar een korte uitvoerinstructie: welke database, in welke volgorde en wat de verwachte uitkomst is.

Schrijf je analyse in het Nederlands. Engelse technische termen zijn prima en hebben vaak de voorkeur.

We verwachten geen perfect of volledig resultaat. Er is bewust meer te doen dan in de tijd past. We kijken vooral naar hoe je werkt en denkt: wat je onderzoekt, welke keuzes je maakt, wat je laat liggen en waarom.
