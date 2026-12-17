# Stenmark Kamin & Värme – designförslag

10 statiska HTML-sidor. Inga byggberoenden.

## GitHub Pages
Lägg ZIP-filens innehåll i repositoryts rot. Aktivera Settings → Pages → Deploy from a branch → main → / (root). .nojekyll ingår. Alla interna länkar är relativa. Canonical, sitemap och robots pekar på https://stkv.se; justera vid annan slutlig domän.

## Funktioner
Meny, sökning, bildförstoring och formulärgranskning körs lokalt. Formuläret öppnar ett e-postutkast som besökaren själv skickar. Ingen backend eller betalning är ansluten. Biskopens felanmälan, intresseanmälan och lediga objekt länkar till de riktiga befintliga flödena.

## Material och medier
Originalwebbplats och relevanta undersidor lästes 17 december 2026. Se sources.json för exakta mediaadresser, videokälla och betyg. Alla bilder och Alphasols film finns lokalt i assets/. Förhandsvisningen bäddar in medierna och behöver ingen extern bildserver. sources.json bevarar originalkällorna. fetch-media.py finns kvar som ett valfritt verktyg för att uppdatera bildfiler.

## Omdömen
Daterade källhänvisningar och länkar till rätt profil. Inga påhittade betyg eller citat. Reco-profilen för Eldoform har två omdömen; kundrelationerna anges som okontrollerade. Ingen Reco-widget hittades på dessa originalwebbplatser. En profil eller designruta utges inte för att vara den riktiga widgeten. Biskopens betyg återges oförändrat, även om det är lägre. För Primo, Forsberg och Atlas kunde inget betyg verifieras.

## SEO och prestanda
Unika titlar, beskrivningar, H1, canonical, Open Graph, sitemap och LocalBusiness/WebPage-JSON-LD. Bildstorlekar, lazy loading, prioriterad hero, systemtypsnitt och liten uppskjuten JavaScript. Stöd för minskad rörelse. Inga uppmätta Lighthouse/Core Web Vitals-värden påstås.

## Inför skarp lansering
Godkänn innehåll och material med kunden. Anslut riktig formulärbackend om serverleverans behövs. Kontrollera integritetspolicy, kontaktuppgifter och aktuella betyg. Gör URL-kartläggning och redirects för originalsidor som inte ingår i förslaget. Inga livewebbplatser har ändrats. Vissa källbilder är illustrationer eller leverantörsbilder; de anges inte som dokumenterade kundprojekt.
