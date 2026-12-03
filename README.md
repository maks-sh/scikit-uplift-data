# scikit-uplift-data

Versioned dataset archives for [scikit-uplift](https://github.com/maks-sh/scikit-uplift). Each dataset can be released independently of the Python package.

## Library dataset catalog

Select a filename to download the archive from its tagged GitHub release. SHA-256 and MD5 are calculated over the compressed `.gz` file. [Dataset API](https://www.uplift-modeling.com/en/latest/api/datasets/index.html)

| Dataset | Python loader | Release file | SHA-256 | MD5 |
| --- | --- | --- | --- | --- |
| Criteo Uplift Prediction, full | `fetch_criteo(percent10=False)` | [`criteo.csv.gz`](https://github.com/maks-sh/scikit-uplift-data/releases/download/criteo-v1/criteo.csv.gz) | `2716e1bf0fd157a93b5bf86924d9088419dfbac2022c6cd90030220634f616dc` | `d2236769ef69e9be52556110102911ec` |
| Criteo Uplift Prediction, original 10% sample | `fetch_criteo(percent10=True)` | [`criteo10.csv.gz`](https://github.com/maks-sh/scikit-uplift-data/releases/download/criteo-v1/criteo10.csv.gz) | `020cfae1dab2ab02fa3d0cea89eccbc6f1e8ad32de43afbe142fbce4aa8f8b44` | `fe159bcee2cea57548e48eb2d7d5d00c` |
| Lenta BigTarget | `fetch_lenta()` | [`lenta_dataset.csv.gz`](https://github.com/maks-sh/scikit-uplift-data/releases/download/lenta-v1/lenta_dataset.csv.gz) | `b531544f6c072d22f232d91e20ffcaca265acf224e02687502a40e6d56135682` | `6ab28ff0989ed8b8647f530e2e86452f` |
| MegaFon Uplift Competition | `fetch_megafon()` | [`megafon_dataset.csv.gz`](https://github.com/maks-sh/scikit-uplift-data/releases/download/megafon-v1/megafon_dataset.csv.gz) | `cdcb2d052b90f8eefa75937d5540f114d0748ea231d95e2778dd6760478e4a00` | `ee8d45a343d4d2cf90bb756c93959ecd` |
| X5 RetailHero, training labels | `fetch_x5()` | [`uplift_train.csv.gz`](https://github.com/maks-sh/scikit-uplift-data/releases/download/x5-v1/uplift_train.csv.gz) | `e03129b2db0fafc42bd639d58f69ba93bc776e24d1ab764225eedbd52c83f105` | `1e8cc349ec573a25a3ae476938dc6c74` |
| X5 RetailHero, customers | `fetch_x5()` | [`clients.csv.gz`](https://github.com/maks-sh/scikit-uplift-data/releases/download/x5-v1/clients.csv.gz) | `bfca1719b862735ae9816ed9bbba6924931c6a4dff761c481efe9addff458429` | `b9cdeb2806b732771de03e819b3354c5` |
| X5 RetailHero, purchases | `fetch_x5()` | [`purchases.csv.gz`](https://github.com/maks-sh/scikit-uplift-data/releases/download/x5-v1/purchases.csv.gz) | `f280ae96125909f528218c5939763a05a169d6c742a18b53fcb6f422c04826f7` | `9930b62febb9b321b35d6dabc06d5bb1` |
| Hillstrom / MineThatData | `fetch_hillstrom()` | [`hillstorm_no_indices.csv.gz`](https://github.com/maks-sh/scikit-uplift-data/releases/download/hillstrom-v1/hillstorm_no_indices.csv.gz) | `bab6578f60db5d792f1c2372c502f029152a5249cf5ea84390f3b7f885d7234f` | `a68a81291f53a14f4e29002629803ba3` |

Keep all three X5 files in the same cache directory. The `x5-v1` release includes recompressed `uplift_train.csv.gz` and `purchases.csv.gz`. `fetch_x5` in scikit-uplift 0.5.1 requires the older gzip MD5 values for those two files (`2720bbb659daa9e0989b2777b6a42d19` and `48d2de13428e24e8b61d66fef02957a8`, respectively). `clients.csv.gz` matches the 0.5.1 cache. [X5 release notes](https://github.com/maks-sh/scikit-uplift-data/releases/tag/x5-v1) · [0.5.1 loader](https://github.com/maks-sh/scikit-uplift/blob/v0.5.1/sklift/datasets/datasets.py#L257-L305)

Criteo’s `target_col` selects `visit`, `conversion` or `all`. Its `treatment_col` selects `treatment`, `exposure` or `all`. Hillstrom’s `target_col` selects `visit`, `conversion`, `spend` or `all`. These options read the same archive for the selected dataset and sample size.

## Sources and terms

The library's [MIT license](https://github.com/maks-sh/scikit-uplift/blob/master/LICENSE) covers its software. Each dataset retains its provider's terms.

- **Criteo.** `criteo.csv.gz` is Criteo’s full v2.1 archive (`criteo-research-uplift-v2.1.csv.gz`, 13,979,592 records), renamed for the scikit-uplift cache. Its SHA-256 matches Criteo’s official file. `criteo10.csv.gz` is the original 10% sample used by `fetch_criteo(percent10=True)` (1,397,960 records). [Official v2.1 file](https://huggingface.co/datasets/criteo/criteo-uplift/blob/main/criteo-research-uplift-v2.1.csv.gz) · [Criteo release notes](https://github.com/maks-sh/scikit-uplift-data/releases/tag/criteo-v1)
- **Criteo attribution and license.** Cite Eustache Diemert, Artem Betlei, Christophe Renaudin and Massih-Reza Amini, *A Large Scale Benchmark for Uplift Modeling* (AdKDD 2018). Criteo licenses its dataset under CC BY-NC-SA 4.0. Credit the authors, link the license, identify changes, use the data for noncommercial purposes and apply ShareAlike when sharing adaptations. [Criteo terms and citation](https://ailab.criteo.com/criteo-uplift-prediction-dataset/) · [License](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- **Lenta.** Lenta provided the campaign data for the 2020 BigTarget hackathon with Microsoft. The event announcement describes access for participants. [Hackathon announcement](https://habr.com/ru/companies/microsoft/articles/506960/)
- **MegaFon.** MegaFon provided the 2021 Uplift Competition data. The competition lists its training CSV and other materials. A third party also lists a MegaFon release. The third-party file has no verified match to the loader's MD5. [Official competition data](https://ods.ai/tracks/df21-megafon/competitions/megafon-df21-comp/data) · [Third-party release](https://github.com/jszymon/uplift_sklearn_data/releases/tag/Megafon)
- **X5 Retail Group.** The RetailHero competition lists `retailhero-uplift.zip` with the original CSVs and a baseline. [RetailHero data](https://ods.ai/competitions/x5-retailhero-uplift-modeling/data)
- **Kevin Hillstrom / MineThatData.** Hillstrom published a CSV for the 2008 email analytics challenge and invited readers to analyze it. The loader uses the spelling `hillstorm` in its cache filename. [Original challenge and CSV link](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html)
