# Wednesday — технический preflight будущего EPUB

Статус: **STATIC_PREFLIGHT_ONLY / PACKAGING_BLOCKED**. Не сборка, не PASS, не receipt, не output manifest. Проверены только доступные через GitHub исходные данные, staging-рецепт и код закреплённой ревизии. Команды ниже — воспроизводимые проверки для отдельного авторизованного checkout; в текущей задаче они не запускались. EPUB, релиз, Auto и изменения официального состояния не выполнялись.

## 1. Воспроизводимая база

- Book-state: [8c75fd3e0ef34f4d2d07b7f2f130c3f15ec397cc](https://github.com/tim8es/book-translator-private/tree/8c75fd3e0ef34f4d2d07b7f2f130c3f15ec397cc/books/wednesday-tehlor-kay-mejia).
- Workflow: [cdf05a5582542c754abc411873a733b46e915c6d](https://github.com/tim8es/book-translator/tree/cdf05a5582542c754abc411873a733b46e915c6d); профиль orchestrator из agent-manifest.json: AGENTS.md, docs/ORCHESTRATION.md, docs/QUALITY_CONVERGENCE.md. В частности, ORCHESTRATION.md:72–87, 125–129, 413–427. Не переключать на main движка и не подменять источник.
- BUILD-PLAN.md blob `0c68654489b803441f8bc4124cf889956c8c2d3d`; assets.json blob `14b204c3f6457a1fb79ec5d40d7fadcce4c8f251`; prepare-assets.py blob `8059612895ef07ffd0c323a9ca20890f6681beab`.
- source-manifest.json blob `fe3f84833e6928099afabf2c991b1223aaedde13`; progress.json blob `b9cbcfca97a9a66298af8d547c8df0c4c381fcf1`; review-ledger.json blob `26aed6f9aeb0a5101594bcaaf415aadaaef82f53`.
- Активный источник: source-000003, Markdown, SHA-256 `a05b15ea2322331c4bb9ac4334a335398aa30e9cde4c9309c96c37c077b954a6`, Git blob `00b25f5ec5b47f5cb7bc011fed8112e2466387fb`. Из прочитанного содержимого подтверждены 50 standalone `***` (после trim). PDF — отдельный сохранённый оригинал визуальных ресурсов, не активный Markdown.
- На этом snapshot: 39 units, порядок/ID/пути progress и manifest совпадают; 39 записей acceptance содержат source SHA, совпадающий с manifest, и translation SHA; 20 reviewed с последним PASS, совпадающим по SHA из acceptance и workflow revision; 19 translated. Это сверка записей, не повторное вычисление SHA всех файлов и не исполнение canonical preflight. У units001/004 нет ledger records; unit003 — seq18, открыто wed-u003-002-recheck. Final не готов. Preview больше не заблокирован отсутствием translated/reviewed статусов, но его полный preflight не подтверждён.

## 2. Проверка штатных вариантов по коду

| Вариант | Что реально поддерживается | Ограничение для этого snapshot |
|---|---|---|
| Обычный `build --format epub` | 39 упорядоченных XHTML в spine; отдельный nav на все 39; опциональный JPEG cover-image через metadata.cover_path | cover-image не добавляет img в unit001. Нет входа для staging XHTML/CSS, титульного JPEG или декоративных JPEG. |
| Markdown renderer | Ссылки с локальными фрагментами, специальный комментарий bt-anchor, разрешение уникального фрагмента между units; bt-scene-break превращается в hr | Произвольный HTML запрещён; Markdown image не является поддержанным изображением, standalone *** не имеет специального правила. 35 подписей unit003 сейчас не содержат ссылок. |
| `layout_mode = original_xhtml_v1` | Сохранение ресурсов и исходной структуры существующего EPUB, проверка исходного SHA, соответствие переводов текстовым XHTML и блокам; оригинальные artwork/TOC сохраняются без изменений | Текущий source_format=markdown, layout_mode отсутствует. PDF и Markdown не являются ZIP EPUB. Режим ожидает оригинальный EPUB и число переводов, равное числу его текстовых документов, а не универсальное соответствие 39 Markdown units. Нет подтверждённого source EPUB, paragraph mapping или coverage для этого режима. Не устанавливать layout_mode, не создавать фиктивный EPUB-источник. |

Точные места реализации:
- [epub_cli.py:197–275](https://github.com/tim8es/book-translator/blob/cdf05a5582542c754abc411873a733b46e915c6d/scripts/workflow/epub_cli.py#L197-L275) — corpus verified, status/review gates, выбор preserve и link bindings.
- [epub_cli.py:293–335](https://github.com/tim8es/book-translator/blob/cdf05a5582542c754abc411873a733b46e915c6d/scripts/workflow/epub_cli.py#L293-L335), [372–425](https://github.com/tim8es/book-translator/blob/cdf05a5582542c754abc411873a733b46e915c6d/scripts/workflow/epub_cli.py#L372-L425) — canonical unit payloads, cover_path, dispatch и запись EPUB/manifest.
- [epub_output.py:361–514](https://github.com/tim8es/book-translator/blob/cdf05a5582542c754abc411873a733b46e915c6d/scripts/workflow/epub_output.py#L361-L514) — допустимая разметка; [610–631](https://github.com/tim8es/book-translator/blob/cdf05a5582542c754abc411873a733b46e915c6d/scripts/workflow/epub_output.py#L610-L631) — разрешение фрагментов; [646–724](https://github.com/tim8es/book-translator/blob/cdf05a5582542c754abc411873a733b46e915c6d/scripts/workflow/epub_output.py#L646-L724) — OPF/spine/nav/ZIP; [812–855](https://github.com/tim8es/book-translator/blob/cdf05a5582542c754abc411873a733b46e915c6d/scripts/workflow/epub_output.py#L812-L855) — проверка 39 spine, непустого текста body, точного соответствия nav/spine и cover resource. Валидатор не доказывает 50 графических переходов и 35 ссылок внутри unit003.
- [epub_preserve.py:571–667](https://github.com/tim8es/book-translator/blob/cdf05a5582542c754abc411873a733b46e915c6d/scripts/workflow/epub_preserve.py#L571-L667), [970–1022](https://github.com/tim8es/book-translator/blob/cdf05a5582542c754abc411873a733b46e915c6d/scripts/workflow/epub_preserve.py#L970-L1022), [1180–1246](https://github.com/tim8es/book-translator/blob/cdf05a5582542c754abc411873a733b46e915c6d/scripts/workflow/epub_preserve.py#L1180-L1246) — анализ оригинального EPUB, проверка числа текстовых документов/блоков, сохранение исходных ресурсов и нетекстовых документов. Preserve не генерирует недостающие изображения, не превращает PDF в EPUB, не переводит автоматически исходное нетекстовое оглавление.

**Вывод проверки интерфейсов:** в закреплённой ревизии нет штатного способа одновременно выполнить все требования оформления данного PDF/Markdown и сохранить 39 канонических units. Обычная сборка — единственный применимый к текущему типу источника штатный экспорт; preserve — штатный вариант для другого типа входных данных, здесь неприменим. Для 35 видимых ссылок существует низкоуровневый механизм Markdown fragment links, но отсутствуют сами связи в каноне; добавление ссылок/якорей требует отдельной согласованной процедуры принятия и проверки (не текущая задача). Для графики необходима отдельная санкционированная поддержка упаковки активов с доказанной привязкой к units, либо отдельно согласованная процедура с подлинным EPUB-источником и проверенной миграцией; ни одна не утверждена. Не считать ручной ZIP postprocessing, staging HTML или изменение metadata штатным решением.

## 3. Проверки до какой-либо сборки

В отдельном checkout закрепить оба SHA из §1. Использовать штатную установку указанной ревизии, не копировать код в book-state и не выполнять новые workflow. Из корня book-state с установленным закреплённым CLI:

```sh
git rev-parse HEAD
git status --porcelain
git ls-tree HEAD books/wednesday-tehlor-kay-mejia/review-inputs/epub-packaging/
python scripts/book.py validate wednesday-tehlor-kay-mejia
python scripts/book.py build-status wednesday-tehlor-kay-mejia --format epub --allow-unreviewed --json
python scripts/book.py build-status wednesday-tehlor-kay-mejia --format epub --json
```

Последние три — диагностические проверки, не команда build. Сверить точную ревизию CLI (если установлен в отдельном каталоге, запускать его штатной командой из правильного workspace). Не интерпретировать exit 0 build-status как готовность: missing/stale также возвращают 0, strict=False и preview не требует PASS (epub_cli.py:438–451). Проверить структурные ошибки, corpus.state, актуальность всех acceptance/ledger hashes, отсутствие recovery marker .workflow/source-promotion.json и конфликтов/активных claims; final требует 39 current PASS и 39 reviewed. Не снимать блокеры вручную.

Независимая read-only сверка всех файлов (Python stdlib, вывод только ID, счётчики и ошибки, не текст книги):

```python
import hashlib, json, pathlib, re
b = pathlib.Path("books/wednesday-tehlor-kay-mejia")
def load(name):
    return json.loads((b / name).read_text(encoding="utf-8"))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def marks(path):
    return sum(x.strip() == "***" for x in path.read_text(encoding="utf-8").splitlines())
m, sm, pr = [load(n) for n in ("metadata.json", "source-manifest.json", "progress.json")]
units, srcs = pr["chapters"], sm["extracted"]
assert m["workflow"]["resolved_revision"] == "cdf05a5582542c754abc411873a733b46e915c6d"
assert m["source_format"] == "markdown"
assert len(units) == len(srcs) == m["chapter_count"] == sm["chapter_count"] == 39
active = b / "source" / m["source_file"]
assert digest(active) == m["source"]["sha256"] == sm["source_sha256"]
assert active.stat().st_size == sm["source_size_bytes"]
assert marks(active) == 50
counts = []
for i, (u, s) in enumerate(zip(units, srcs), 1):
    assert u["number"] == s["number"] == i and u["unit_id"] == s["unit_id"]
    assert u["source_path"] == s["path"]
    a = u["translation_acceptance"]
    sp, tp = b / s["path"], b / u["translation_path"]
    assert digest(sp) == s["sha256"] == a["source_sha256"], u["unit_id"]
    assert digest(tp) == a["translation_sha256"], u["unit_id"]
    counts.append((u["unit_id"], marks(sp), marks(tp)))
print("source/target scene markers per unit:", counts)
print("totals:", sum(x[1] for x in counts), sum(x[2] for x in counts))
assert sum(x[1] for x in counts) == sum(x[2] for x in counts) == 50
assert all(s == t for _, s, t in counts)
toc = b / units[2]["translation_path"]
text = toc.read_text(encoding="utf-8")
print("TOC nonempty lines:", sum(bool(x.strip()) for x in text.splitlines()))
print("Markdown fragment links:", len(re.findall(r"\[[^\]\n]+\]\(#[A-Za-z_][A-Za-z0-9_.:-]*\)", text)))
```

Для текущего snapshot через GitHub уже установлено: unit003 source/target по 36 непустых строк (заголовок + 35 подписей, порядок подтверждён seq18), 0 Markdown ссылочных назначений. Не заменять эту проверку подсчётом системного nav. Проверка пофайловых SHA и числа сцен по всем 39 единицам выше ещё не выполнена. Совпадение числа сцен недостаточно: по каждой из 50 страниц assets.json сопоставить конкретную позицию PDF → unit_id/номер standalone маркера → границу соответствующего принятого перевода, без вставок по предположению. Сохранить таблицу 50 уникальных соответствий без публикации текста; расхождения передать координатору, не менять source.

## 4. Активы и шаблоны: воспроизводимые проверки без EPUB

В проверенном GitHub listing staging есть семь файлов, включая BUILD-PLAN.md, assets.json, prepare-assets.py и четыре шаблона, но нет images/. В assets.json уже зафиксированы идентификаторы PDF и трёх JPEG; это свидетельство прежнего локального извлечения, не повторная проверка бинарников текущим сеансом. В авторизованном изолированном checkout разрешено отдельно проверить рецепт (не запускалось здесь):

```sh
python books/wednesday-tehlor-kay-mejia/review-inputs/epub-packaging/prepare-assets.py .
```

Скрипт проверяет размер/SHA-256/Git blob PDF и каждого JPEG, JPEG boundaries и readback до/после записи staging; не перезаписывает отличающиеся байты. Сверить вывод с assets.json: три JPEG, размеры 1485×2356, 1527×2291, 1770×642; исходные xrefs 7/4, 451, 652 соответственно. Размеры изображения проверить независимо декодером, без перекодирования. Никаких бинарных коммитов в текущей задаче.

Статически подтверждено: cover.xhtml содержит один img с alt; title-page.xhtml содержит один img с alt и каждый номер эпизода 101–108 ровно один раз; scene-divider.xhtml.fragment содержит один декоративный img с пустым alt; CSS задаёт max-width и height:auto, для виньетки ширину 6.875em. Шаблоны не являются входами обычного EPUB builder. В cover/title шаблонах src=images/..., во фрагменте ../images/...; в итоговом размещении под EPUB/text/ проверить относительное разрешение всех src и CSS href. Не объявлять шаблоны совместимыми с будущим ZIP без такой проверки. Требуется утверждение политики одного видимого cover или двух размещений одного JPEG; также утверждение русских библиографических данных и написания кредитов (BUILD-PLAN.md).

## 5. Проверки будущего артефакта (только после отдельного разрешения на штатную сборку)

| Проверка | Воспроизводимый критерий |
|---|---|
| ZIP/OPF | ZIP testzip без ошибок; mimetype первый STORED, ровно application/epub+zip; container.xml → существующий OPF; уникальные IDs и ZIP members. Все manifest resources существуют; нет dangling локальных ссылок/фрагментов. |
| 39 units | По OPF spine itemref → manifest href → XHTML сверить уникальность, число 39, порядок и соответствие manifest unit_id. Обложка в unit001, титул в unit004; декоративный фрагмент не отдельный spine unit. Никаких искусственных units. |
| Обложка и титул | Ровно один OPF cover-image; JPEG титула отдельный item. Извлечь bytes из ZIP, сравнить размеры файлов, SHA-256 и Git blob с assets.json; проверить размеры изображения. В unit001 фактический img, в unit004 фактический img + доступные русские кредиты; политика дублирования явно утверждена. |
| 50 разделителей | Один уникальный JPEG виньетки, 50 img ссылок на этот ресурс в canonical spine docs, ни одной лишней. Сверить их unit_id/позиции по таблице PDF → markers → accepted target. Сверить bytes с assets.json, отсутствие буквальных *** вместо виньетки; нет лишних hr вместо рисунка. |
| 35 видимых ссылок | В XHTML unit003 ровно 35 видимых ссылок на units005–039 в этом порядке, все href/fragment существуют, подписи соответствуют принятым заголовкам/оглавлению. Системный nav отдельно: при обычном renderer 39 links в порядке spine (не урезать его до 35). Проверять XML по namespace, нормализовать относительные пути относительно XHTML/OPF, не сравнивать только строки имён. |
| Текст/доступность | Сопоставить 39 текущих переводов с видимым текстом XHTML с учётом разрешённой разметки и отдельно утверждённых текстовых представлений графики; проверить отсутствие потерь/дублирования, copyright, курсив, диалоги, alt и lang. |
| Реальные рендеры | EPUBCheck с записанной версией и отчётом, штатный validator; два независимых reader/renderer с версиями, узкий экран и масштабирование; открытие на обложке, библиотечная миниатюра, титул после оглавления, переходы по всем 35 ссылкам, все 50 виньеток на правильных границах, отсутствие растяжения/обрезки/пустых страниц. |
| Provenance | SHA-256 итогового EPUB == output manifest artifact_sha256, unit_count=39, preview flag соответствует назначению, input fingerprint/state revisions актуальны. Повтор build-status проверять для правильного режима и имени. Финальный результат только при всех reviewed/current PASS и успешных проверках. |

Никакие проверки готового ZIP, EPUBCheck или двух рендеров сейчас не выполнены: EPUB не создавался. Никаких findings этим документом не закрывать. Итоговые пробелы: отсутствует штатная интеграция staged JPEG/XHTML/CSS в текущий Markdown builder; отсутствует сопоставление 50 позиций; отсутствуют 35 ссылочных назначений в unit003; нет утверждённых решений по дублю обложки и кредитам; нет бинарных assets в staging и нет полного повторного corpus/acceptance preflight; 19 units ещё не reviewed. Доказательств необходимости менять исходный PDF или активный Markdown в рамках этой проверки нет. Требуется отдельное согласование, а не обход текущего процесса.
