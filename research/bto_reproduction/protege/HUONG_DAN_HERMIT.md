# Mở BTO trong Protégé bằng bộ tệp đã khóa và kiểm tra nhất quán bằng HermiT

## Các tệp

| Tệp | Vai trò |
|---|---|
| `bto_protege_wrapper.ttl` | Ontology bọc, chỉ `owl:imports <http://w3id.org/emmo-bto/bto>`. Cần vì Protégé đọc `catalog-v001.xml` ở thư mục của tệp được mở, còn `external/bto` không được đặt thêm gì. |
| `catalog-v001.xml` | 54 IRI → tệp cục bộ: 52 import của manifest T08 và 2 IRI của B (ontology IRI, version IRI). B được trỏ thẳng tới `external/bto/battery-testing-ontology-schema-and-individuals.ttl` bằng đường dẫn tương đối, không chép. |
| `imports/<repo>/<commit>/<path>` | 49 tệp lấy bằng `git show` đúng commit trong manifest, SHA-256 khớp manifest. |
| `typed/` | Cùng bộ tệp trên, cộng lớp phủ `bto_typed_properties.ttl` khai báo kiểu cho 15 tên thuộc tính dễ đọc của B. Có catalog và tệp bọc riêng, xem mục cuối. |
| `../protege_catalog.py` | Sinh lại tất cả những thứ trên; dừng nếu B hoặc bất kỳ tệp import nào lệch SHA-256. |
| `../ProtegeCheck.java` | Kiểm tra không cần GUI bằng chính OWL API, bộ đọc catalog, HermiT và plugin Explanation của Protégé. |

Sinh lại (kết quả đúng: `54 IRIs mapped, 49 files written, absent: 1` rồi `typed/: 15 readable properties declared`):

```powershell
& 'D:\Project_3\.venv-bto\Scripts\python.exe' -I -X utf8 'D:\Project_3\research\bto_reproduction\protege_catalog.py'
```

## Cần biết trước khi mở

- Import `https://w3id.org/emmo/domain/chemicalsubstance/0.4.0-beta/chemicalsubstance` (do electrochemistry import) không có trong closure khóa: tag/đường dẫn không tồn tại ở commit ghim. Catalog cố ý trỏ nó tới `imports/ABSENT_not_in_locked_closure.ttl` (không tồn tại), để Protégé báo thiếu import thay vì tự tải một bản khác trên mạng.
- `electrochemistry.ttl` và `electrochemicalquantities.ttl` có hai lần trong manifest (commit `e6edd0f` theo nhánh, `0a3c77f` theo tag 0.12.1-beta) nhưng SHA-256 giống hệt. OWL API chỉ nạp một lần theo ontology ID, nên không ảnh hưởng nội dung.
- OWL là logic đơn điệu: thêm tiên đề không làm ontology đang mâu thuẫn trở thành nhất quán, nhưng có thể làm ontology đang nhất quán trở thành mâu thuẫn. Vì thiếu chemicalsubstance, kết quả "nhất quán" chỉ đúng cho closure hiện có.

## Bước 1. Bộ nhớ (thường không cần)

Closure chỉ có 21.816 axiom nên mức mặc định thường đủ. Nếu Protégé báo thiếu bộ nhớ, mở `conf\jvm.conf` trong thư mục cài Protégé 5.6.5 và bỏ dấu `#` ở dòng `max_heap_size=8G`, rồi khởi động lại.

## Bước 2. Mở ontology bọc

1. Protégé → **File › Open…** → chọn `D:\Project_3\research\bto_reproduction\protege\bto_protege_wrapper.ttl`.
   Không dùng *Open from URL* và không mở thẳng tệp B trong `external\bto`: khi đó Protégé không thấy catalog và sẽ tải imports từ web, không còn là bộ tệp đã khóa.
2. Nếu Protégé hỏi về import thiếu `.../chemicalsubstance/0.4.0-beta/chemicalsubstance`, chọn **No/Cancel**, không chỉ tệp hay URL khác. Protégé vẫn mở phần còn lại.
3. Kiểm tra đã nạp đúng:
   - Danh sách ontology ở ô *active ontology* trên thanh công cụ phải có 49 mục (47 ontology import, B và ontology bọc). Nếu khác, so với danh sách tệp do `ProtegeCheck.java` in ra (mục cuối).
   - Tab **Entities › Annotation properties**: có `hasMeasurementUnit` và `hasNumericalValue` với IRI `https://w3id.org/emmo#hasMeasurementUnit`, `https://w3id.org/emmo#hasNumericalValue`. Thuộc tính thật của EMMO nằm ở Object/Data properties với IRI `emmo:EMMO_bed1d005…`, `emmo:EMMO_faf79f53…`; nếu Protégé hiển thị theo nhãn thì hai mục cùng tên, cần xem IRI ở đầu khung.
   - Tab **Individuals**: chọn `BatterySampleLength1`; giá trị `"50"` và đơn vị `MeasurementUnit1` nằm ở khung *Annotations*, không ở *Property assertions*.

## Bước 3. Chạy HermiT

1. **Reasoner** → chọn **HermiT 1.4.3.456**.
2. (Tùy chọn, cho nhanh) **Reasoner › Configure… › Initialization**: chỉ cần kiểm tra nhất quán thì có thể bỏ bớt các mục tính trước. Giữ *Class hierarchy* nếu muốn xem thêm lớp không thỏa mãn.
3. **Reasoner › Start reasoner** (Ctrl+R).
4. Đọc kết quả:
   - **Không nhất quán**: Protégé hiện hộp thoại *Inconsistent ontology* → bấm **Explain**, chép lại các axiom trong lời giải thích đầu tiên.
   - **Nhất quán**: không có hộp thoại lỗi. Kiểm thêm:
     - Ở tab Individuals, chọn `BatterySampleLength1`, mục *Same Individual As* (kể cả dòng suy luận, nền vàng) không có `BatterySampleWidth1`.
     - Nếu đã giữ *Class hierarchy*, xem `owl:Nothing` ở cây lớp suy luận. Lớp con nào ở đó là lớp không thỏa mãn (coherence), một chuyện khác với nhất quán, và em chưa kiểm.
5. Không lưu (Ctrl+S) đè lên tệp bọc hay catalog. Muốn giữ tiên đề suy luận thì dùng **File › Export inferred axioms as ontology…** và lưu thành tệp mới trong `results\`.

## Kết quả tham chiếu (chạy không GUI ngày 17/10/2026)

Dùng chính OWL API, bộ đọc catalog và plugin HermiT 1.4.3 của Protégé 5.6.5; catalog là bộ ánh xạ duy nhất, không tải từ web:

- Closure: 49 ontology, 21.816 axiom; một import thiếu (chemicalsubstance 0.4.0-beta).
- HermiT: `isConsistent = true` (14–27 giây). `BatterySampleLength1` không `sameAs` `BatterySampleWidth1`.
- OWL API để lại **16 triple của B không dịch được** sang OWL 2 DL (EMMO không có triple nào như vậy):
  - 14/15 triple `owl:equivalentProperty` nối tên dễ đọc với IRI UUID của EMMO, gồm `hasMeasurementUnit`, `hasNumericalValue`, `hasReferenceUnit`, `hasStringValue`… Chỉ `hasProperty` được dịch.
  - `<https://w3id.org/emmo/domain/battery/battery#BatteryTimeSeriesDataSet> owl:equivalentClass battery:battery_d9b99b14…`, triple nằm trong B nhưng nói về lớp của domain-battery.
  - `bto:RawBatterySample rdfs:subClass chameo:RawSample`: viết sai, đúng phải là `rdfs:subClassOf`.

Lý do: theo đặc tả ánh xạ RDF sang OWL 2, triple `owl:equivalentProperty` chỉ thành tiên đề khi cả hai thuộc tính được khai báo là object property hoặc data property. B không khai báo kiểu cho các tên dễ đọc như `emmo:hasMeasurementUnit`. Vì vậy các tên này chỉ là annotation property, các khẳng định của Length1/Width1 không mang ngữ nghĩa logic, chuỗi suy luận inverse functional → `sameAs` → mâu thuẫn ở `hasNumericalValue` không xảy ra.

## Cách diễn giải

- **Đã chứng minh:** với OWL 2 DL theo cách OWL API, tức cách Protégé, đọc B, thì B cùng closure khóa (thiếu chemicalsubstance) là nhất quán theo HermiT.
- **Không chứng minh được:** B nhất quán theo đúng ý tác giả. owlrl chạy luật OWL RL trực tiếp trên triple nên dùng được 14 triple trên, suy ra `Length1 owl:sameAs Width1`. Khi khai báo kiểu cho 15 thuộc tính (mục cuối), HermiT cũng báo không nhất quán.
- HermiT dùng ngữ nghĩa OWL 2 DL, khác chế độ suy luận lúc truy vấn của Stardog, nên kết quả này không nói gì về bảng kết quả trong bài.

## Chạy lại kiểm tra không GUI (PowerShell)

Lắp classpath từ chính các jar của Protégé, gồm cả các jar lồng bên trong (owlexplanation nằm trong plugin Explanation; luôn cần vì Java biên dịch cả tệp), rồi chạy:

```powershell
$P = "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Stanford.Protege_Microsoft.Winget.Source_8wekyb3d8bbwe\Protege-5.6.5"
$CP = "$env:TEMP\protege_cp2"
New-Item -ItemType Directory -Force "$CP\x" | Out-Null
'owlapi-osgidistribution', 'protege-editor-owl', 'guava', 'slf4j-api', 'jsr305', 'commons-io',
'org.apache.servicemix.bundles.javax-inject', 'log4j-over-slf4j' | ForEach-Object { Copy-Item "$P\bundles\$_.jar" $CP }
Copy-Item "$P\plugins\org.semanticweb.hermit-1.4.3.456.jar" $CP
Add-Type -AssemblyName System.IO.Compression.FileSystem
foreach ($jar in "$P\bundles\owlapi-osgidistribution.jar", "$P\plugins\org.semanticweb.hermit-1.4.3.456.jar",
                 "$P\plugins\explanation-workbench-3.0.1.jar") {
    $zip = [IO.Compression.ZipFile]::OpenRead($jar)
    $zip.Entries | Where-Object { $_.FullName -like '*.jar' } |
        ForEach-Object { [IO.Compression.ZipFileExtensions]::ExtractToFile($_, "$CP\x\$($_.Name)", $true) }
    $zip.Dispose()
}
Set-Location D:\Project_3\research\bto_reproduction
java -Xmx8G -cp "$CP\*;$CP\x\*" ProtegeCheck.java protege\bto_protege_wrapper.ttl --hermit 2>&1 | Select-String -NotMatch 'SLF4J'
java -Xmx8G -cp "$CP\*;$CP\x\*" ProtegeCheck.java protege\typed\bto_protege_wrapper.ttl --explain 2>&1 | Select-String -NotMatch 'SLF4J'
```

Cần JDK 11 trở lên (máy đang có Temurin 21). Lệnh đầu kết thúc bằng `HermiT isConsistent = true`, lệnh sau in `false` rồi justification (khoảng 1 phút).

## Kiểm giả thuyết bằng lớp phủ khai báo kiểu (`typed/`)

**Giả thuyết:** nếu 15 tên dễ đọc được hiểu đúng là thuộc tính tương đương với thuộc tính UUID của EMMO, thì Length1 và Width1 dùng chung `MeasurementUnit1` sẽ bị suy ra là một (`sameAs`), và hai giá trị 50, 70 của thuộc tính functional `hasNumericalValue` gây mâu thuẫn.

**Cách làm, không sửa B:** `typed/bto_typed_properties.ttl` chỉ có 15 dòng dạng `emmo:hasMeasurementUnit a owl:ObjectProperty`. Kiểu của mỗi dòng được chép từ IRI UUID tương ứng trong closure khóa, không gõ tay: 11 object property (kể cả `hasProperty`, vốn đã được dịch) và 4 data property. OWL API chỉ dùng imports closure của chính B để quyết định kiểu cho các triple của B, nên một tệp chỉ import B sẽ không đổi được gì. Vì vậy `typed/catalog-v001.xml` trỏ import `http://w3id.org/emmo-chameo/chameo` của B (chỉ B import IRI này) tới lớp phủ, còn lớp phủ import lại đúng tệp chameo đã khóa qua IRI `urn:x-bto-reproduction:locked/chameo`. Mọi ánh xạ khác giống catalog gốc.

**Mở trong Protégé:**

1. Đóng Protégé nếu đang mở bản gốc, hoặc chọn mở ở cửa sổ mới, để B không bị dùng lại từ lần nạp trước.
2. **File › Open…** → `D:\Project_3\research\bto_reproduction\protege\typed\bto_protege_wrapper.ttl`. Import thiếu chemicalsubstance: chọn No/Cancel như Bước 2.
3. Kiểm tra: danh sách ontology có 50 mục (thêm `urn:x-bto-reproduction:typed-properties`); `hasMeasurementUnit` giờ nằm ở **Object properties**, `hasNumericalValue` ở **Data properties**; ở `BatterySampleLength1` giá trị nằm trong *Property assertions*.
4. Chọn HermiT, **Start reasoner** → hộp thoại *Inconsistent ontology* → **Explain**. Lời giải thích phải gồm đúng 9 axiom như dưới.

**Kết quả (không GUI, 17/10/2026, [kết quả thô](../results/protege_typed_hermit_explain.txt)):** closure 50 ontology, 21.835 axiom; triple không dịch được của B còn 2 (lớp `BatteryTimeSeriesDataSet` và lỗi `rdfs:subClass`). HermiT trả `isConsistent = false`. owlexplanation chỉ tìm ra **một** justification (đã hỏi tối đa 5), gồm 9 axiom:

| Nguồn | Axiom |
|---|---|
| EMMO | `InverseFunctionalObjectProperty(EMMO_67fc0a36…)` (= `hasMetrologicalReference`) |
| EMMO | `SubObjectPropertyOf(EMMO_bed1d005… EMMO_67fc0a36…)` |
| EMMO | `FunctionalDataProperty(EMMO_faf79f53…)` |
| B | `EquivalentObjectProperties(EMMO_bed1d005… emmo:hasMeasurementUnit)` |
| B | `EquivalentDataProperties(EMMO_faf79f53… emmo:hasNumericalValue)` |
| B | `hasMeasurementUnit(BatterySampleLength1, MeasurementUnit1)`, `hasMeasurementUnit(BatterySampleWidth1, MeasurementUnit1)` |
| B | `hasNumericalValue(BatterySampleLength1, "50")`, `hasNumericalValue(BatterySampleWidth1, "70")` |

Đọc lời giải thích: `MeasurementUnit1` là đơn vị của cả hai cá thể qua một thuộc tính inverse functional, nên Length1 = Width1. Khi đó cá thể này có hai giá trị khác nhau cho một thuộc tính functional, vô lý. `hasReferenceUnit` và 12 tương đương còn lại không tham gia. Giả thuyết được xác nhận bằng reasoner OWL 2 DL, khớp với kết quả `sameAs` của owlrl. Em nhận xét thêm: lỗi nằm ở cách mô hình hóa, khi dùng chung một cá thể đơn vị cho nhiều đại lượng trong khi EMMO coi quan hệ này là inverse functional. Vấn đề không nằm ở kiểu chuỗi của `"50"`, `"70"`. Phạm vi vẫn như trên: thiếu chemicalsubstance (thêm vào cũng không hết mâu thuẫn, do tính đơn điệu) và chưa kiểm coherence.
