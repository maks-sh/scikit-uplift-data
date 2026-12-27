# scikit-uplift-data

Versioned dataset archives for [scikit-uplift](https://github.com/maks-sh/scikit-uplift). Each dataset can be released independently of the Python package.

## Library dataset catalog

[Compare uplift modeling datasets](https://www.uplift-modeling.com/en/latest/user_guide/datasets/index.html) to choose an experiment by treatment, outcome, size and reuse terms.

Select a filename to download the archive from its tagged GitHub release. Checksums refer to the distributed asset bytes. [Dataset API](https://www.uplift-modeling.com/en/latest/api/datasets/index.html)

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
| Lazada voucher targeting | `fetch_lazada()` | [`lzd_data_public.zip`](https://github.com/maks-sh/scikit-uplift-data/releases/download/lazada-v1/lzd_data_public.zip) | `a657288e9a54539008004b321fcf986737e94aeea8468b9d70b96f6a974e73db` | `545bb0eae05cca58f0d813a990ed9cba` |
| Orange Belgium churn | `fetch_orange()` | [`churn_uplift_anonymized.csv.gz`](https://github.com/maks-sh/scikit-uplift-data/releases/download/orange-v1/churn_uplift_anonymized.csv.gz) | `029179b40f33423cc29e590e41149d3842c264e6127dd8a4fe7eafc8093f112b` | `6934e2b5f684215bda654465900a8ea6` |
| Michigan household experiment | `fetch_michigan()` | [`michigan-42238.tab.gz`](https://github.com/maks-sh/scikit-uplift-data/releases/download/michigan-v1/michigan-42238.tab.gz) | `c7587f36c7460bfb935b4c219dba73eaca60df8bf650d17ea1207d55c6a2c146` | `f365930b6c84a6964856f0ddff426aae` |
| Gym attendance incentives | `fetch_gym()` | [`fitness_clean_deid.csv.gz`](https://github.com/maks-sh/scikit-uplift-data/releases/download/gym-v1/fitness_clean_deid.csv.gz) | `02d4309994f74baf35c2954196ba47f30c60a3d49283126f68c4b50d9b9ebb02` | `985ef23dc10fd7236230a9acfae26202` |
| Criteo UVET | `fetch_criteo_uvet()` | [19 CSV.gz parts](https://github.com/maks-sh/scikit-uplift-data/releases/tag/criteo-uvet-v1) | [SHA256SUMS](https://github.com/maks-sh/scikit-uplift-data/releases/download/criteo-uvet-v1/SHA256SUMS) | — |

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

- **Lazada voucher targeting.** Kailiang Zhong, Fengtong Xiao, Yan Ren, Yaorong Liang, Wenqing Yao, Xiaofeng Yang and Ling Cen released this voucher campaign dataset with [DESCN (KDD 2022)](https://arxiv.org/abs/2207.09920). This release mirrors their original ZIP byte for byte, including its [license and copyright notices](https://github.com/kailiang-zhong/DESCN/blob/main/data/Lazada_dataset/LICENSE). The archive contains 926,669 targeted training records and 181,669 randomized test records. [Data, source links and upstream MD5 checksums](https://github.com/kailiang-zhong/DESCN/tree/main/data/Lazada_dataset)
- **Orange Belgium churn.** Orange Belgium provided the churn campaign data. Credit Théo Verhelst, Denis Mercier, Jeevan Shrestha, Gianluca Bontempi and the Machine Learning Group at ULB. This noncommercial research mirror losslessly gzip-compresses the CSV from the authors' repository. Decompression reproduces all original bytes. The file has 11,896 records. [Original dataset and citation](https://github.com/TheoVerhelst/Churn-Uplift-Dataset-Paper) · [OpenML license declaration (CC BY-NC-ND, version unspecified)](https://api.openml.org/api/v1/json/data/45580)
- **Michigan household experiment.** Alan S. Gerber, Donald P. Green and Christopher W. Larimer (2010). *Social Pressure and Voter Turnout: Evidence from a Large-Scale Field Experiment*. [Yale Dataverse, V2](https://doi.org/10.60600/YU/CGMWNW), [file 42238](https://dataverse.yale.edu/api/access/datafile/42238/metadata), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The 2,332,374-byte archive decompresses to the complete 20,061,989-byte TAB including its header, 344,084 rows and all 16 columns in source order. [Checksums](checksums/michigan-v1.sha256) · [Reproduction script](scripts/prepare_michigan.py). Respect privacy and the [Yale Dataverse terms](https://researchdata.yale.edu/yale-dataverse-terms-of-use). Do not attempt re-identification.
- **Gym attendance incentives.** Copyright © 2026 Ebru Isgin, Simon Condliffe and Matt Saboe. *Gym Use Behavioral Economics Experiment*, version 1. The release applies lossless gzip compression to the complete 389-row CSV. The authors' two experiment flags identify 245 unique participants. [Dataset and DOI](https://doi.org/10.5281/zenodo.18866086) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Criteo UVET.** Credit Artem Betlei, Mariia Vladimirova, Victor Girou and Thibaud Rahier, *UVET: A Partitioning Approach for Continuous Treatment Assignment At Scale* (NeurIPS 2026). This noncommercial research mirror contains all 86,708,561 rows from [Criteo's official release](https://huggingface.co/datasets/criteo/uvet-benchmark/tree/d2701b0d23e1d30942c44e24bed0d88fbde23281). The source data and these release parts are licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

### Reproducing the Michigan archive

Download the [Yale TAB export](https://dataverse.yale.edu/api/access/datafile/42238) into a private directory as `michigan-42238.tab`, including its header. From this repository, run the following commands with the path to that directory. The reference build used CPython 3.12.16 and zlib 1.4, level 9, a zero timestamp and no embedded filename. Other encoders may produce different compressed bytes.

```sh
study=/path/to/private/directory
repo="$PWD"
python3 scripts/prepare_michigan.py "$study/michigan-42238.tab" "$study/michigan-42238.tab.gz"
(cd "$study" && shasum -a 256 -c "$repo/checksums/michigan-v1.sha256")
```

### Reproducing UVET release parts

The script reads one original CSV on standard input. Use a new output directory and verify the published SHA-256 manifest before distributing the parts. Gzip encoders can produce different compressed bytes from the same input.

```sh
mkdir uvet-parts
python3 scripts/prepare_uvet.py train uvet-parts < uvet_benchmark_train.csv
python3 scripts/prepare_uvet.py test uvet-parts < uvet_benchmark_test.csv
(cd uvet-parts && shasum -a 256 -c ../checksums/criteo-uvet-v1.sha256)
```
