# scikit-uplift-data

Versioned dataset archives for [scikit-uplift](https://github.com/maks-sh/scikit-uplift). Each dataset can be released independently of the Python package.

## Library dataset catalog

The following filenames and MD5 values are the ones `sklift.datasets` expects in its local cache. The loader checks the **compressed bytes**, so recompressing the same CSV can change the result. X5 needs all three files in the same directory. [Dataset API](https://www.uplift-modeling.com/en/latest/api/datasets/index.html) · [Loader source at the revision checked](https://github.com/maks-sh/scikit-uplift/blob/0038e659428f6e7a49b935b850651cd9a9db3f54/sklift/datasets/datasets.py)

| Dataset | Python loader | Cache filename | Expected MD5 |
| --- | --- | --- | --- |
| Criteo Uplift Prediction, full | `fetch_criteo(percent10=False)` | `criteo.csv.gz` | `d2236769ef69e9be52556110102911ec` |
| Criteo Uplift Prediction, legacy 10% sample | `fetch_criteo(percent10=True)` | `criteo10.csv.gz` | `fe159bcee2cea57548e48eb2d7d5d00c` |
| Lenta BigTarget | `fetch_lenta()` | `lenta_dataset.csv.gz` | `6ab28ff0989ed8b8647f530e2e86452f` |
| MegaFon Uplift Competition | `fetch_megafon()` | `megafon_dataset.csv.gz` | `ee8d45a343d4d2cf90bb756c93959ecd` |
| X5 RetailHero, training labels | `fetch_x5()` | `uplift_train.csv.gz` | `2720bbb659daa9e0989b2777b6a42d19` |
| X5 RetailHero, customers | `fetch_x5()` | `clients.csv.gz` | `b9cdeb2806b732771de03e819b3354c5` |
| X5 RetailHero, purchases | `fetch_x5()` | `purchases.csv.gz` | `48d2de13428e24e8b61d66fef02957a8` |
| Hillstrom / MineThatData | `fetch_hillstrom()` | `hillstorm_no_indices.csv.gz` | `a68a81291f53a14f4e29002629803ba3` |

Criteo’s `target_col` selects `visit`, `conversion` or `all`. Its `treatment_col` selects `treatment`, `exposure` or `all`. Hillstrom’s `target_col` selects `visit`, `conversion`, `spend` or `all`. These options read the same archive for the selected dataset and sample size.

## Sources and terms

The library's [MIT license](https://github.com/maks-sh/scikit-uplift/blob/master/LICENSE) covers its software. Each dataset retains its provider's terms.

- **Criteo.** Criteo publishes `criteo-research-uplift-v2.1.csv.gz` on Hugging Face. The file page lists SHA-256 `2716e1bf0fd157a93b5bf86924d9088419dfbac2022c6cd90030220634f616dc`. This digest applies only to that upstream file. Compatibility with the two cache files above is unverified. A newly drawn 10% sample needs its own filename, version and sampling method. [Official file and digest](https://huggingface.co/datasets/criteo/criteo-uplift/blob/main/criteo-research-uplift-v2.1.csv.gz)
- **Criteo attribution and license.** Cite Eustache Diemert, Artem Betlei, Christophe Renaudin and Massih-Reza Amini, *A Large Scale Benchmark for Uplift Modeling* (AdKDD 2018). Criteo licenses its dataset under CC BY-NC-SA 4.0. Credit the authors, link the license, identify changes, use the data for noncommercial purposes and apply ShareAlike when sharing adaptations. [Criteo terms and citation](https://ailab.criteo.com/criteo-uplift-prediction-dataset/) · [License](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- **Lenta.** Lenta provided the campaign data for the 2020 BigTarget hackathon with Microsoft. The event announcement describes access for participants. [Hackathon announcement](https://habr.com/ru/companies/microsoft/articles/506960/)
- **MegaFon.** MegaFon provided the 2021 Uplift Competition data. The competition lists its training CSV and other materials. A third party also lists a MegaFon release. The third-party file has no verified match to the loader's MD5. [Official competition data](https://ods.ai/tracks/df21-megafon/competitions/megafon-df21-comp/data) · [Third-party release](https://github.com/jszymon/uplift_sklearn_data/releases/tag/Megafon)
- **X5 Retail Group.** The RetailHero competition lists `retailhero-uplift.zip` with the original CSVs and a baseline. [RetailHero data](https://ods.ai/competitions/x5-retailhero-uplift-modeling/data)
- **Kevin Hillstrom / MineThatData.** Hillstrom published a CSV for the 2008 email analytics challenge and invited readers to analyze it. The loader uses the spelling `hillstorm` in its cache filename. [Original challenge and CSV link](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html)
