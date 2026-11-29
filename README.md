# gta-vi-pc-monitor
GTA VI magyar nyelvű, mesterséges intelligenciával támogatott fejlesztési monitoringrendszer.

## AI-jelentés és frissesség

- A PortWatch [élő JSON](https://portwatch-vi.xyz/data/tracker.json) és [GitHub-másolata](https://raw.githubusercontent.com/4lwayz/portwatch-vi/main/data/tracker.json) adja a ranglistát. A [Does Leonida Boot](https://doesleonidaboot.com/api/snapshot), az [idővonal](https://gta6-port-timeline.vercel.app/data/timeline.json), az [UFD](https://tech.ufdmedia.com/trackers/gta-vi-pc-port/) és a [GTA PC Port](https://gtapcport.org/) szolgálhat új események és eredeti mérési hivatkozások felderítésére. Az archivált GTA VI PC Race utolsó mérése 2026. november 28.
- A friss állításokat az eredeti, dátumozott kiadási jegyzetben, mérési naplóban vagy issue-ban ellenőrizd. Ha az ismert forrásokban nincs új információ, keress új projekteket, eredeti kiadásokat és független méréseket. Rögzítsd a buildet, a hardvert, a profilt és a mérés típusát. A beállítások és a pontos metrika hiányát jelöld.
- A `checked_at` és `analyzed_at` a futás tényleges UTC ideje. Az `observed_at` a teszt ismert időpontja, a `reported_at` az eredmény eredeti közlése. A régi adatok újraolvasásakor a mérési és közlési dátum változatlan. Az átlag és a medián külön mező. A frissebb teszt eredménye az eredeti forrásra mutasson.
- A natív PC-kiadás státuszát közvetlen Rockstar és Take-Two forrásból ellenőrizd. A felhőjáték és a Remote Play külön státusz, az elérhetőség eszközönként és régiónként eltérhet.
- A jelentés JSON-ját a kiadási workflow validálja, majd ugyanabból a fájlból elkészíti az `ai_analysis.js` helyi példányt a `file://` módban megnyitott oldalhoz. Kézi jelentésfrissítés után futtasd a `python3 scripts/bundle-analysis.py` parancsot a projekt gyökerében.
- Az ütemezett GitHub-indítást az `AI_AUTOMATION_ENABLED` repóváltozó vezérli. Az azonosított Claude PR-jainak validálása ettől független. A böngésző külön tölti a ranglistát és az idővonalat.
