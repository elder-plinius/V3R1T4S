## What
Glacier RGI2000-v7.0-G-13-53637 (Ulugh Muztagh, eastern Kunlun), surge-type class 3 in the Lovell et al. v4 table, had a surge in which the ITS_LIVE speed between about km 5 and km 9 of its RGI 7.0 flowline jumped in the second half of August 2024 to more than 3 times the segment's own median over all image pairs and stayed there for more than a year, after a slower rise of the winter speed at km 5-8 from about 20 to about 80 m/yr between 2021/22 and 2023/24, with ICESat-2 showing the trunk near km 5 about 59 m lower on 30 December 2025 than on 3 January 2024 and the tongue at km 9.5-11 about 55-60 m higher in March-September 2026 than in 2021 and October 2024, and this event has no row in the public event catalogue of Guillet et al. 2025 (197 rows) and was not found in the regional surge lists that a search turned up, as far as these could be read.

## Check it yourself
`sh verify-it-yourself/run_checks.sh` (Python standard library, a second). Expected last line: PASS

## Compared to
| table | cell | value | URL | fetched |
|---|---|---|---|---|
| Guillet et al. 2025, public event list | RGI2000-v7.0-G-13-53637 | no row among 197 events | https://raw.githubusercontent.com/gregguillet/surge_events_catalogue/HEAD/surge_events.csv | 2026-12-26 17:30 UTC |
| Lovell et al. 2026, inventory v4 | same glacier | surge-type, class 3, no event dates | https://zenodo.org/records/24978507 | Sat Dec 26 17:03:31 UTC 2026 |
| Ke et al. 2024, event table 2000-2020 | same glacier | surge-type, no event | https://doi.org/10.6084/m9.figshare.26816068.v1 | 2026-12-26 18:50 UTC |

## Not claimed
- Not "first seen": a company web page (https://constellarstudio.github.io/cn/cases/glacier_velocity/, online since 3 April 2026) shows this glacier as the fastest of its mountain on a map of mean 2025 speeds and says that glaciers there surge. It names no glacier, no start and no height change.
- Not "absent from Guillet et al. 2025" as such: the public list covers about 150 of the paper's 246 glaciers.
- The start in August 2024 is measured against the glacier's own median over all image pairs. Winter speeds at km 5-8 had been rising since 2022 (about 20, 44, 80 m/yr), and a pulse of about five weeks in September 2023 reached 243 m/yr; against the quiet years before 2022 the
  middle was already about four times faster from September 2023.
- Heights on the tongue rest on few passes: three in 2021, one on 2 October 2024 (still low), three in 2026. The front position is optical and supports the result; it is not the second data set.
- The front began to move in early October 2025 and passed its old mapped position about the end of November 2025.
- Checked on 30 December 2026: A. Hill, master's thesis, Cambridge, July 2025, on 19 surge-type glaciers of the Kunlun Shan (https://doi.org/10.17863/CAM.137570). Its text and table do not contain this glacier or this event; its nearest glacier (RGI60-13.36226 there, 36.42 N 87.264 E) is another one, about 10 km west. Its figures were not viewed. The panel files were written before the thesis could be opened.

## Credits
ITS_LIVE v2.2 (Gardner et al., NASA JPL, https://its-live.jpl.nasa.gov); ICESat-2 ATL06 through OpenAltimetry (NASA, https://openaltimetry.earthdatacloud.nasa.gov); RGI 7.0 (RGI Consortium, https://nsidc.org/data/nsidc-0770/versions/7); Copernicus GLO-30 and Sentinel-2 (ESA);
Lovell et al. 2026 (https://doi.org/10.1038/s43017-025-00757-9); Guillet et al. 2022 and 2025; Guo et al. 2023; Ke et al. 2024; ConstellarStudio for the earliest public sign. Credit name: Prathana Shrestha.
