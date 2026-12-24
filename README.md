# iha-dokuman-arama

Türkçe İHA teknik dokümanları üzerinde sözcüksel (BM25), yoğun vektör (`multilingual-e5-small` + FAISS) ve Reciprocal Rank Fusion (RRF) tabanlı hibrit aramayı aynı değerlendirme setinde karşılaştıran küçük bir deneysel arama projesidir.

## Yapı

- `data/docs/`: Genel mühendislik bilgisine dayalı 12 Türkçe teknik Markdown dokümanı.
- `data/eval_questions.json`: 35 etiketli soru (12 `terim`, 12 `anlamsal`, 6 `karma`, 5 `kapsam_disi`).
- `src/chunker.py`: `#` ve `##` başlıklarına göre bölme, uzun bölümlerde örtüşmeli pencereleme (`max_words=160`, `overlap_words=30`).
- `src/bm25_search.py`: Türkçe küçük harf normalizasyonu (`İ -> i`, `I -> ı`) ve `BM25Okapi` araması.
- `src/vector_search.py`: `intfloat/multilingual-e5-small` ile `passage: ` / `query: ` ön ekli gömme üretimi, L2 normalizasyon ve `faiss.IndexFlatIP`.
- `src/hybrid_search.py`: RRF ile sıra tabanlı birleştirme ve ham kosinüs benzerliğine dayalı kapsam dışı eşik kontrolü (`check_answerable`).
- `src/evaluate.py`: `Hit@1`, `Hit@3`, `Hit@5`, `MRR`, kategori kırılımı, eşik kalibrasyonu ve rapor üretimi.
- `src/cli.py`: Tek sorgu veya `--eval` çalıştırmak için komut satırı arayüzü.

## Kurulum

Python 3.12 önerilir:

```bash
uv venv --python 3.12 .venv
.venv/bin/pip install -r requirements.txt
```

## Kullanım

Testleri çalıştırmak için:

```bash
OMP_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false .venv/bin/pytest -v
```

Benchmark raporunu yeniden üretmek için:

```bash
./scripts/run_benchmark.sh
```

Tek sorgu çalıştırmak için (varsayılan kalibre eşik `0.8268` otomatik uygulanır; kapatmak için `--no-threshold` verilebilir):

```bash
OMP_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false .venv/bin/python -m src.cli \
  "PID denetleyicisinde integral windup nedir?" \
  --mode hybrid --top-k 3
```

Kapsam dışı eşik kontrolünü kapatmak için:

```bash
OMP_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false .venv/bin/python -m src.cli \
  "PID denetleyicisinde integral windup nedir?" \
  --mode hybrid --top-k 3 --no-threshold
```

Karşılaştırmalı değerlendirme tablosunu terminalde görmek için:

```bash
OMP_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false .venv/bin/python -m src.cli --eval
```

macOS / Apple Silicon üzerinde OpenMP çakışmalarını ve Hugging Face tokenizer uyarılarını önlemek için `OMP_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false` ön eki kullanılır.

## Yöntem (Kısa Matematiksel Özet)

**Kosinüs benzerliği:** Gömme vektörleri `float32` olarak üretildikten sonra L2 normu 1 olacak şekilde ölçeklenir (`v_hat = v / ||v||_2`). İki birim vektörün iç çarpımı doğrudan kosinüs benzerliğine eşittir:

```text
cos(q, d) = <q_hat, d_hat>
```

Bu nedenle `faiss.IndexFlatIP` üzerinde tam (exact) iç çarpım araması kosinüs benzerliğine göre sıralama verir.

**Reciprocal Rank Fusion (RRF):** BM25 skorları ile kosinüs benzerlikleri farklı ölçeklere sahiptir. Bu projede skor normalizasyonu yerine yalnızca sıra bilgisini kullanan RRF uygulanır (`k = 60`):

```text
score(d) = w_bm25 / (k + rank_bm25(d)) + w_vec / (k + rank_vec(d))
```

## Benchmark Sonuçları

Aşağıdaki değerler `./scripts/run_benchmark.sh` çıktısından alınmıştır (`12` doküman, `74` parça, `max_words=160`, `overlap_words=30`, `30` cevaplanabilir ve `5` kapsam dışı soru, toplam süre `3.6 sn`):

| Mod | Hit@1 | Hit@3 | Hit@5 | MRR | Terim Hit@1 | Anlamsal Hit@1 | Karma Hit@1 | Kapsam Dışı Red | Yanlış Red |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| bm25 | 0.867 | 0.933 | 0.933 | 0.900 | 1.000 | 0.667 | 1.000 | 100.00% | 0.00% |
| vector | 0.833 | 1.000 | 1.000 | 0.911 | 1.000 | 0.583 | 1.000 | 100.00% | 0.00% |
| hybrid | 0.900 | 0.967 | 0.967 | 0.933 | 1.000 | 0.750 | 1.000 | 100.00% | 0.00% |

Eşik kalibrasyonu (`intfloat/multilingual-e5-small` ham kosinüs skorları):

- Kalibre edilen eşik: `0.8268`
- Cevaplanabilir sorgular: min `0.8332`, ortalama `0.8849`, maks `0.9291`
- Kapsam dışı sorgular: min `0.7817`, ortalama `0.8050`, maks `0.8204`

Ayrıntılı çıktı ve parça boyutu kontrolü `results/benchmark_report.md` ve `results/benchmark_metrics.json` dosyalarındadır.

## Sınırlılıklar

- **Küçük veri seti ve eşik aşırı uyumu riski:** Korpus 12 doküman, değerlendirme seti 35 sorudan oluşur. `0.8268` eşiği aynı 35 soru üzerinden kalibre edildiği için `%100` kapsam dışı red ve `%0` yanlış red oranı gerçek dünya genellemesi olarak okunmamalıdır. Daha büyük ve alana yakın (zor) kapsam dışı sorularda ayrı bir doğrulama/test ayrımı gerekir.
- **E5 skor kümelenmesi:** `multilingual-e5-small` kosinüs benzerlikleri dar ve yüksek bir aralıkta (`0.78 - 0.93`) yoğunlaşır. Sabit bir eşik farklı korpuslarda yeniden ayarlanmalıdır.
- **Türkçe küçük harf dönüşümü:** `I -> ı` kuralı sorgu ve doküman tarafında tutarlı uygulandığı için `PID` gibi ASCII kısaltmalar `pıd` olarak eşleşir; ancak harici sözlük veya kök bulucu eklendiğinde bu davranışa dikkat edilmelidir.
- **Parça boyutu etkisi:** Bu korpustaki `##` alt başlıkları çoğunlukla 160 kelimenin altında olduğundan `max_words=160` ve `240` aynı parça sayısını (`74`) üretmiştir.
- **Reranker yok:** İkinci aşama bir cross-encoder yeniden sıralayıcı eklenmemiştir.
