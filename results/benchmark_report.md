# Benchmark Raporu

| Mod | Hit@1 | Hit@3 | Hit@5 | MRR | Terim Hit@1 | Anlamsal Hit@1 | Karma Hit@1 | Kapsam Disi Red | Yanlis Red |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| bm25 | 0.867 | 0.933 | 0.933 | 0.900 | 1.000 | 0.667 | 1.000 | 100.00% | 0.00% |
| vector | 0.833 | 1.000 | 1.000 | 0.911 | 1.000 | 0.583 | 1.000 | 100.00% | 0.00% |
| hybrid | 0.900 | 0.967 | 0.967 | 0.933 | 1.000 | 0.750 | 1.000 | 100.00% | 0.00% |

- Model: `intfloat/multilingual-e5-small`
- Korpus: 12 dokuman, 74 parca (`max_words=160`, `overlap_words=30`)
- Kalibre edilen esik (`check_answerable`): `0.8268`
- Kosinus skorlari (cevaplanabilir): min=0.8332, ort=0.8849, maks=0.9291
- Kosinus skorlari (kapsam disi): min=0.7817, ort=0.805, maks=0.8204
- Sure: 3.6 sn

## Parca Boyutu Kontrolu (BM25)

| max_words | overlap | parca sayisi | BM25 Hit@1 | BM25 MRR |
| :---: | :---: | :---: | :---: | :---: |
| 100 | 20 | 78 | 0.867 | 0.901 |
| 160 | 30 | 74 | 0.867 | 0.900 |
| 240 | 40 | 74 | 0.867 | 0.900 |

## Kapsam Disi Soru Detaylari

| ID | En Yuksek Kosinus | Reddedildi mi |
| :---: | :---: | :---: |
| q31 | 0.8077 | Evet |
| q32 | 0.8097 | Evet |
| q33 | 0.7817 | Evet |
| q34 | 0.8204 | Evet |
| q35 | 0.8056 | Evet |
