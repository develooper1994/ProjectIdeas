# Real-world scenario data (optional)

[Unified design](unified_game.md) · [Competitors](competitors.md)

Use real geography, publicly available population estimates, transit patterns and aggregate historical traffic to generate unique puzzle inputs, not to promise realistic forecasts. NIMBY Rails and Logistics Empire already establish real maps in games; see competitor comparison. No real data has been downloaded or integrated. First validate synthetic toy boards.

| Candidate source | Use | Rights/access caveat |
| --- | --- | --- |
| [OpenStreetMap](https://www.openstreetmap.org/copyright) | Street/rail/path topology | ODbL attribution and database share-alike obligations; check derived database separation. |
| [OSMF tile policy](https://operations.osmfoundation.org/policies/tiles/) | Tile-service constraints | Data license does not grant unrestricted tile hosting use; do not bulk-cache public tile server. |
| [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) | Coastlines and broad basemap | Provider states public domain; too coarse for most street-level puzzles. |
| [Copernicus Sentinel data licence](https://ewds.climate.copernicus.eu/licences/ec-sentinel) | Satellite imagery and terrain context | Free/open terms, with conditions including required notices; inspect actual product and attribution. |
| [EU Copernicus data access](https://eu-space.europa.eu/copernicus-data-access) | Data access / products | Free open observations; imagery is a visual layer and not an instant traffic source. |
| [WorldPop](https://www.worldpop.org/faq/) | Gridded population estimates | FAQ describes CC BY 4.0; inspect individual version/dataset and attribution. |
| [GHSL official FAQ](https://human-settlement.emergency.copernicus.eu/faq.php) | Population and settlement context | Free access; review EC reuse and specific dataset terms. |
| [GTFS specification](https://gtfs.org/getting-started/what-is-gtfs/) | Stops, routes, schedules | Open format does not automatically license local agency feed; review provider and snapshots. |
| [Istanbul hourly traffic dataset](https://opendata.b40cities.org/dataset/hourly-traffic-density-data-set) | Historical aggregate traffic intensity | B40 dataset listing. Metadata dated May 2023; raw file/API availability, fields, currentness not verified. |
| [Istanbul traffic density map](https://opendata.b40cities.org/dataset/trafik-yogunluk-haritasi) | Traffic map service lead | Listing links to city service. Confirm permitted reuse, current access and fields before use. |
| [B40 Open Data License](https://opendata.b40cities.org/license) | Use terms for explicitly covered data | Allows commercial/non-commercial reuse under conditions including attribution. Confirm specific underlying source terms. |

## Pipeline

Source + specific dataset/version/license → ingest offline snapshot, provenance and date → simplify geometry to a playable 6–20-node board → aggregate densities or timetable → normalize demand/capacity into toy units → seeded fictional events → validate solvability and objective bounds → publish small level package with attribution (main campaign works offline). Real data remains optional and replaceable; store source and transformed versions separately; review ODbL obligations for derived databases and provider-specific terms. Do not scrape restricted commercial satellite/traffic tiles or personal device tracks. No precise location or GPS required; choose city manually. Do not expose identifiable travel traces or operational infrastructure details.

Istanbul example (illustrative, not measured): a water barrier with land crossings and public transport transfers; morning demand profile differs from evening; an optional fictional extra link or ferry changes demand distribution. Distinguish observed aggregate, estimate, and synthetic scenario parameters. Population is not trip demand; traffic intensity is not a complete origin-destination matrix. Real-data scenario may require stylization and calibration; use aggregate data and clearly label any fictional changes. Satellite imagery can help visual context but should not be required for solving. Render own simple graph. Optional advanced toggle can display licensed imagery when it serves play.

Before implementation fetch samples with permitted access, inspect fields/coverage/quality, record dates/license, document any nontrivial transformation and compare levels to synthetic counterparts. Do not make matches dependent on live API availability. No legal clearance or real-world transport recommendation is implied.
