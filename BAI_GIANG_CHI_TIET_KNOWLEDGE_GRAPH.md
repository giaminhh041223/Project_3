# GIÁO TRÌNH TOÀN DIỆN VỀ ĐỒ THỊ TRI THỨC (KNOWLEDGE GRAPH MASTERCLASS)
> **Tác giả:** Đội ngũ Hỗ trợ Nghiên cứu AI  
> **Dành cho:** Nguyễn Hoàng Gia Minh (MSSV: 20235532) - Sinh viên Viện CNTT&TT (SoICT), ĐHBK Hà Nội  
> **Giảng viên hướng dẫn định hướng:** PGS. TS. Cao Tuấn Dũng  
> **Mục tiêu:** Nắm vững bản chất lý thuyết, cơ sở toán học, kiến trúc kỹ thuật và xu hướng ứng dụng tiên tiến nhất của Knowledge Graph.

---

## MỤC LỤC TỔNG QUAN

1. [CHƯƠNG 1: TỔNG QUAN & TRIẾT LÝ VỀ ĐỒ THỊ TRI THỨC](#chương-1-tổng-quan--triết-lý-về-đồ-thị-tri-thức)
2. [CHƯƠNG 2: BIỂU DIỄN HÌNH THỨC & BẢN THỂ HỌC (ONTOLOGY)](#chương-2-biểu-diễn-hình-thức--bản-thể-học-ontology)
3. [CHƯƠNG 3: BỘ TIÊU CHUẨN SEMANTIC WEB CỦA W3C](#chương-3-bộ-tiêu-chuẩn-semantic-web-của-w3c)
4. [CHƯƠNG 4: HỆ THỐNG LƯU TRỮ: TRIPLESTORE VS PROPERTY GRAPH](#chương-4-hệ-thống-lưu-trữ-triplestore-vs-property-graph)
5. [CHƯƠNG 5: PIPELINE XÂY DỰNG KNOWLEDGE GRAPH TỪ VĂN BẢN](#chương-5-pipeline-xây-dựng-knowledge-graph-từ-văn-bản)
6. [CHƯƠNG 6: NHÚNG ĐỒ THỊ TRI THỨC & SUY LUẬN (KGE)](#chương-6-nhúng-đồ-thị-tri-thức--suy-luận-kge)
7. [CHƯƠNG 7: KNOWLEDGE GRAPH TRONG KỶ NGUYÊN LLM & GRAPHRAG](#chương-7-knowledge-graph-trong-kỷ-nguyên-llm--graphrag)
8. [CHƯƠNG 8: THỰC HÀNH CODE PYTHON (HANDS-ON LAB)](#chương-8-thực-hành-code-python-hands-on-lab)
9. [CHƯƠNG 9: BỘ CÂU HỎI THI VẤN ĐÁP NÂNG CAO VỚI GIẢNG VIÊN](#chương-9-bộ-câu-hỏi-thi-vấn-đáp-nâng-cao-với-giảng-viên)

---

## CHƯƠNG 1: TỔNG QUAN & TRIẾT LÝ VỀ ĐỒ THỊ TRI THỨC

### 1.1. Tri thức là gì? Tháp DIKW
Trong khoa học máy tính và kỹ thuật tri thức, người ta phân biệt thông qua kim tự tháp **DIKW (Data - Information - Knowledge - Wisdom)**:

```mermaid
graph TD
    W["<b>Wisdom (Trí tuệ)</b>: Ra quyết định tối ưu dựa trên tri thức"]
    K["<b>Knowledge (Tri thức)</b>: Mạng lưới ngữ nghĩa kết nối các thông tin, có khả năng suy luận"]
    I["<b>Information (Thông tin)</b>: Dữ liệu đã có ngữ cảnh (Ai, Cái gì, Ở đâu, Khi nào)"]
    D["<b>Data (Dữ liệu)</b>: Các ký hiệu, con số thô chưa xử lý"]

    D --> I --> K --> W
    style K fill:#bbdefb,stroke:#1976d2,stroke-width:2px;
```

* **Dữ liệu (Data):** `"Bách Khoa"`, `"1956"`, `"Hà Nội"`. (Các chuỗi ký tự rời rạc, máy tính không biết chúng có ý nghĩa gì).
* **Thông tin (Information):** `"Trường Đại học Bách Khoa Hà Nội được thành lập vào năm 1956 tại Hà Nội"`. (Đã có ngữ cảnh câu cú).
* **Tri thức (Knowledge):** Biểu diễn thành mạng lưới các Thực thể có kiểu, thuộc tính và liên kết:
  $$\text{ĐHBK Hà Nội} \xrightarrow{\text{loại}} \text{Trường Đại học}$$
  $$\text{ĐHBK Hà Nội} \xrightarrow{\text{thànhLậpNăm}} 1956$$
  $$\text{ĐHBK Hà Nội} \xrightarrow{\text{tọaLạcTại}} \text{Hà Nội}$$
  Kèm theo **luật suy luận**: *Nếu $X$ tọa lạc tại $Y$, và $Y$ thuộc $Z$ thì $X$ tọa lạc tại $Z$*.

### 1.2. Hạn chế của các mô hình truyền thống
Tại sao chúng ta không dùng các giải pháp cơ sở dữ liệu quen thuộc mà lại phải sinh ra Knowledge Graph?

| Tiêu chí | CSDL Quan hệ (RDBMS - SQL) | CSDL Đồ thị thuần (Pure Graph DB) | CSDL Vector (Vector DB) | Đồ thị tri thức (Knowledge Graph) |
| :--- | :--- | :--- | :--- | :--- |
| **Mô hình dữ liệu** | Bảng cố định (Tables, Rows, Columns) | Đỉnh & Cạnh (Nodes, Edges) | Vector số thực nhiều chiều ($\mathbb{R}^d$) | Đồ thị đa quan hệ có ngữ nghĩa hình thức |
| **Lược đồ (Schema)** | Cứng nhắc (Strict Schema), sửa schema rất tốn kém | Không có hoặc Schemaless | Không có cấu trúc ngữ nghĩa quan hệ | Linh hoạt, phân tầng Bản thể học (Ontology) rõ ràng |
| **Quan hệ phức tạp** | Rất chậm khi JOIN nhiều bảng nhiều tầng (JOIN Hell) | Rất nhanh khi duyệt đồ thị (Graph traversal) | Không biểu diễn được quan hệ cụ thể rõ ràng | Nhanh, biểu diễn được vô số loại quan hệ đa chiều |
| **Ngữ nghĩa & Suy luận** | Không có (Máy tính coi dữ liệu chỉ là chuỗi/số) | Rất hạn chế (Chỉ duyệt đường đi, không có logic) | Chỉ đo độ tương đồng góc (Cosine similarity) | **Mạnh nhất**: Có luật logic (OWL), suy luận ra tri thức mới |
| **Tính minh bạch (Explainability)**| Cao (qua câu lệnh SQL) | Cao (qua đường đi đồ thị) | Thấp (Hộp đen khoảng cách vector) | **Rất cao**: Minh chứng từng bước bằng đường đi ngữ nghĩa |

### 1.3. Định nghĩa hình thức về Knowledge Graph
Về mặt toán học, một Knowledge Graph $\mathcal{KG}$ là một **đồ thị đa đồ thị có hướng, có nhãn (Directed Edge-labeled Multigraph)**:
$$\mathcal{KG} = (\mathcal{E}, \mathcal{R}, \mathcal{T})$$
Trong đó:
* $\mathcal{E}$ là tập hợp các **Thực thể (Entities / Nodes)**.
* $\mathcal{R}$ là tập hợp các **Quan hệ ngữ nghĩa (Relations / Predicates / Edge Labels)**.
* $\mathcal{T} \subseteq \mathcal{E} \times \mathcal{R} \times (\mathcal{E} \cup \mathcal{L})$ là tập hợp các **Bộ ba tri thức (Triples / Facts)**.
  * Mỗi bộ ba có dạng $(h, r, t)$ với $h \in \mathcal{E}$ (Head/Subject), $r \in \mathcal{R}$ (Relation/Predicate), và $t \in \mathcal{E} \cup \mathcal{L}$ (Tail/Object).
  * $\mathcal{L}$ là tập hợp các giá trị cụ thể (Literals: số, ngày tháng, chuỗi văn bản).

### 1.4. Triết lý "Things, not strings" (Google, 2012)
Trước năm 2012, công cụ tìm kiếm của Google hoạt động dựa trên kỹ thuật **Information Retrieval (IR)** truyền thống: tìm các trang web có chứa chuỗi từ khóa mà người dùng nhập.
* Nếu người dùng tìm *"Albert Einstein"*, máy tính chỉ tìm các tài liệu có từ `"Albert"` đứng cạnh `"Einstein"`. Nó không biết Einstein sinh ngày nào, vợ là ai, đoạt giải Nobel gì, mất ở đâu nếu câu văn trong tài liệu không viết đúng các từ đó.
* Ngày 16/05/2012, Google công bố **Google Knowledge Graph**:
  > *"The Knowledge Graph enables you to search for things, people or places that Google knows about: landmarks, celebrities, cities, sports teams, buildings, movies, celestial objects, works of art and more. We call this 'Things, not strings'."*

---

## CHƯƠNG 2: BIỂU DIỄN HÌNH THỨC & BẢN THỂ HỌC (ONTOLOGY)

### 2.1. Phân tách kinh điển: TBox (Schema) vs ABox (Data)
Trong ngành Kỹ thuật tri thức (Knowledge Engineering), một hệ tri thức luôn tách rời hai tầng:

```mermaid
graph TD
    subgraph TBox ["<b>TBox (Terminological Box) - Tầng Bản thể học</b>"]
        C_Uni["Class: University"]
        C_Person["Class: Person"]
        C_Prof["Class: Professor"]
        R_Teach["Property: teachAt (Domain: Professor, Range: University)"]
        
        C_Prof -->|rdfs:subClassOf| C_Person
        R_Teach -.->|kết nối| C_Prof
        R_Teach -.->|kết nối| C_Uni
    end

    subgraph ABox ["<b>ABox (Assertion Box) - Tầng Thể hiện dữ liệu</b>"]
        E_Dung["Instance: Cao_Tuan_Dung"]
        E_HUST["Instance: HUST"]
        
        E_Dung -->|rdf:type| C_Prof
        E_HUST -->|rdf:type| C_Uni
        E_Dung -->|teachAt| E_HUST
    end
```

1. **TBox (Terminological Box - Lược đồ khái niệm / Bản thể học)**:
   * Giống như `DDL` (Data Definition Language) trong CSDL: Định nghĩa cấu trúc, quy tắc, không đổi theo thời gian thực.
   * Ví dụ: Định nghĩa lớp `Giảng_viên`, thuộc tính `công_tác_tại`, quy định giảng viên phải là một con người (`Person`).
2. **ABox (Assertion Box - Các khẳng định thực tế)**:
   * Giống như `DML` (Data Manipulation Language): Dữ liệu thực thể cụ thể.
   * Ví dụ: Thực thể cụ thể `PGS. Cao Tuấn Dũng` công tác tại `ĐHBK Hà Nội`.

### 2.2. Bản thể học (Ontology) là gì?
> **Định nghĩa của Tom Gruber (1993):**  
> *"An ontology is an explicit specification of a conceptualization."*  
> (Bản thể học là một sự đặc tả tường minh về một sự quan niệm hóa/mô hình hóa một miền tri thức).

Một Ontology hoàn chỉnh bao gồm 4 thành phần chính:
1. **Lớp (Classes / Concepts):** Các tập hợp thực thể có chung bản chất (ví dụ: `Con_Người`, `Trường_Đại_Học`, `Bệnh_Lý`, `Thuốc`).
2. **Thuộc tính quan hệ đối tượng (Object Properties):** Mối liên kết giữa thực thể này với thực thể khác (ví dụ: `hướngDẫnSinhViên`, `điềuTrịBệnh`).
3. **Thuộc tính dữ liệu (Datatype Properties):** Mối liên kết giữa thực thể với một giá trị nguyên thủy (ví dụ: `cóHọTên` $\rightarrow$ chuỗi, `cóTuổi` $\rightarrow$ số nguyên).
4. **Tiên đề và Ràng buộc (Axioms & Constraints):** Các luật logic quy định miền tri thức.

### 2.3. Các đặc tính logic mô tả (Description Logics - DL) của Quan hệ
Đây là phần kiến thức toán học nền tảng mà các giảng viên kỳ cựu rất thích hỏi để kiểm tra xem bạn hiểu bản chất hay chỉ học vẹt:

* **Tính đối xứng (Symmetric Property):**
  $$\forall x, y: R(x, y) \implies R(y, x)$$
  *Ví dụ:* `làBạnVới`, `kếtHônVới`. Nếu $A$ kết hôn với $B$ thì máy tự suy ra $B$ kết hôn với $A$.
* **Tính bất đối xứng (Asymmetric Property):**
  $$\forall x, y: R(x, y) \implies \neg R(y, x)$$
  *Ví dụ:* `làChaCủa`. Nếu $A$ là cha của $B$ thì $B$ chắc chắn không thể là cha của $A$.
* **Tính bắc cầu (Transitive Property):**
  $$\forall x, y, z: R(x, y) \land R(y, z) \implies R(x, z)$$
  *Ví dụ:* `nằmTrong`, `trựcThuộc`. Viện CNTT&TT trực thuộc ĐHBK Hà Nội; ĐHBK Hà Nội trực thuộc Bộ GD&ĐT $\implies$ Viện CNTT&TT trực thuộc Bộ GD&ĐT.
* **Tính nghịch đảo (Inverse Property):**
  $$\forall x, y: R_1(x, y) \iff R_2(y, x)$$
  *Ví dụ:* `làThầyCủa` nghịch đảo với `làHọcTròCủa`.
* **Ràng buộc miền xác định (Domain) & Miền giá trị (Range):**
  * `Domain(côngTácTại) = Cán_Bộ` (Chủ thể của quan hệ bắt buộc phải là một cán bộ).
  * `Range(côngTácTại) = Cơ_Quan` (Đối thể của quan hệ bắt buộc phải là một cơ quan).
  $\implies$ Nếu đồ thị có khẳng định: `(X, côngTácTại, Y)` thì hệ suy luận tự động kết luận: $X$ là `Cán_Bộ` và $Y$ là `Cơ_Quan` mà không cần khai báo tường minh!

---

## CHƯƠNG 3: BỘ TIÊU CHUẨN SEMANTIC WEB CỦA W3C

World Wide Web Consortium (W3C) do ngài Tim Berners-Lee sáng lập đã chuẩn hóa toàn bộ công nghệ biểu diễn tri thức thông qua kiến trúc Semantic Web:

```mermaid
flowchart TB
    SPARQL["SPARQL (Truy vấn đồ thị tri thức)"]
    OWL["OWL (Logic bản thể học & Suy luận)"]
    RDFS["RDFS (Phân cấp Lớp và Thuộc tính)"]
    RDF["RDF (Mô hình dữ liệu Bộ ba)"]
    URI["URI / IRI (Định danh tài nguyên toàn cầu)"]

    URI --> RDF --> RDFS --> OWL --> SPARQL
```

### 3.1. URI / IRI (Internationalized Resource Identifier)
Trong Web truyền thống, URL dẫn tới trang web. Trong Semantic Web, **URI/IRI dẫn tới chính thực thể đó trong thế giới thực**:
* Ví dụ URI của trường ĐHBK Hà Nội:  
  `https://hust.edu.vn/resource/HUST`
* Để viết ngắn gọn, người ta dùng **Prefix**:
  * Định nghĩa: `@prefix hust: <https://hust.edu.vn/resource/> .`
  * Khi đó, thực thể được gọi là: `hust:HUST`, `hust:Cao_Tuan_Dung`.

### 3.2. RDF (Resource Description Framework)
RDF là chuẩn mô hình dữ liệu quy định mọi sự thật phải được phân rã thành:
$$\text{Subject} \xrightarrow{\text{Predicate}} \text{Object}$$

Các định dạng lưu trữ RDF phổ biến:
1. **Turtle (`.ttl`)**: Định dạng dễ đọc nhất cho con người.
2. **N-Triples (`.nt`)**: Mỗi dòng là một bộ ba đầy đủ, cực kỳ tối ưu cho xử lý dữ liệu lớn (Big Data / Spark).
3. **JSON-LD (`.jsonld`)**: Định dạng chuẩn hóa nhúng trực tiếp vào mã nguồn HTML trang web để Google đọc hiểu SEO.
4. **RDF/XML**: Định dạng XML thời kỳ đầu (hiện nay ít dùng hơn do cồng kềnh).

#### Ví dụ một file Turtle (.ttl) chuẩn:
```turtle
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix ex:   <http://example.org/hust/> .

# Định nghĩa Lớp (TBox)
ex:Teacher a rdfs:Class .
ex:University a rdfs:Class .

# Định nghĩa Thuộc tính (TBox)
ex:teachAt a rdf:Property ;
    rdfs:domain ex:Teacher ;
    rdfs:range ex:University .

# Khẳng định Thực thể cụ thể (ABox)
ex:CaoTuanDung a ex:Teacher ;
    rdfs:label "Cao Tuấn Dũng"@vi ;
    ex:teachAt ex:HUST ;
    ex:startedYear "2000"^^xsd:gYear .

ex:HUST a ex:University ;
    rdfs:label "Hanoi University of Science and Technology"@en ,
               "Đại học Bách Khoa Hà Nội"@vi ;
    ex:establishedYear "1956"^^xsd:gYear .
```
*(Ghi chú: Ký tự `a` trong Turtle là viết tắt của `rdf:type` - biểu thị thực thể thuộc lớp nào).*

### 3.3. SPARQL (Ngôn ngữ truy vấn đồ thị chuẩn W3C)
Nếu CSDL quan hệ có SQL thì Semantic Web có **SPARQL**. Cơ chế của SPARQL dựa trên **Basic Graph Pattern (BGP) Matching**: Bạn vẽ một đồ thị mẫu có chứa biến số (ký hiệu dấu `?`), hệ thống sẽ tìm trong đồ thị tri thức những node/cạnh khớp hoàn toàn với mẫu đó.

#### Ví dụ truy vấn SPARQL:
*Đề bài:* "Tìm tên tất cả các giảng viên đang công tác tại các trường đại học thành lập trước năm 1960":
```sparql
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX ex:  <http://example.org/hust/>

SELECT ?teacherName ?uniName ?estYear
WHERE {
    ?teacher rdf:type ex:Teacher ;
             rdfs:label ?teacherName ;
             ex:teachAt ?uni .
             
    ?uni rdf:type ex:University ;
         rdfs:label ?uniName ;
         ex:establishedYear ?estYear .
         
    FILTER (?estYear < 1960)
}
ORDER BY ASC(?estYear)
```

---

## CHƯƠNG 4: HỆ THỐNG LƯU TRỮ: TRIPLESTORE VS PROPERTY GRAPH

Trong thực tế kỹ thuật, có 2 trường phái lưu trữ đồ thị tri thức lớn nhất:

```mermaid
graph LR
    KG["Knowledge Graph Storage"]
    KG --> Triplestores["<b>RDF Triplestores</b><br/>(W3C Standard)"]
    KG --> LPG["<b>Labeled Property Graph (LPG)</b><br/>(Industrial Standard)"]

    Triplestores --> T_Tech["Công nghệ: Apache Jena, OpenLink Virtuoso, GraphDB<br/>Truy vấn: SPARQL<br/>Ưu điểm: Suy luận logic OWL chuẩn, liên kết toàn cầu bằng URI"]
    LPG --> L_Tech["Công nghệ: Neo4j, Amazon Neptune, Memgraph<br/>Truy vấn: Cypher<br/>Ưu điểm: Cực nhanh khi duyệt đồ thị, gán thuộc tính trực tiếp lên cạnh"]
```

### So sánh chi tiết:

| Đặc tính | RDF Triplestore (Ví dụ: GraphDB, Jena) | Labeled Property Graph (Ví dụ: Neo4j) |
| :--- | :--- | :--- |
| **Đơn vị dữ liệu cốt lõi** | Bộ ba `(Subject, Predicate, Object)` | Đỉnh (Node), Cạnh (Relationship), Nhãn (Label), Thuộc tính (Properties) |
| **Gán thuộc tính cho cạnh** | Rất phức tạp (Phải dùng kỹ thuật Reification hoặc chuẩn mới RDF-star `RDF*`) | **Cực kỳ dễ dàng**: Cạnh có thể chứa trọng số, thời gian, thuộc tính key-value tùy ý |
| **Khả năng suy luận (Inference)**| **Có sẵn**: Tích hợp sẵn Reasoner suy luận luật RDFS/OWL | Không có sẵn (Phải tự viết code thuật toán hoặc cài plugin GDS) |
| **Ngôn ngữ truy vấn** | **SPARQL** (dựa trên Graph Pattern Matching) | **Cypher** (cú pháp trực quan dạng ASCII Art: `(a)-[:REL]->(b)`) |
| **Ứng dụng phổ biến** | Các viện nghiên cứu, thư viện số học thuật, hệ thống y tế chuẩn hóa | Ứng dụng doanh nghiệp, phát hiện gian lận ngân hàng, mạng xã hội, hệ thống gợi ý |

---

## CHƯƠNG 5: PIPELINE XÂY DỰNG KNOWLEDGE GRAPH TỪ VĂN BẢN

Để đi từ một văn bản báo chí hoặc tài liệu thô thành đồ thị tri thức hoàn chỉnh, chúng ta thực hiện pipeline 4 giai đoạn chuẩn:

```mermaid
flowchart TD
    Raw["Văn bản thô (Unstructured Text)"] --> NER["<b>1.1 NER</b>: Nhận diện thực thể tên riêng"]
    NER --> NED["<b>1.2 Entity Linking (NED)</b>: Khử nhập nhằng, gán URI"]
    NED --> RE["<b>1.3 Relation Extraction</b>: Trích xuất quan hệ"]
    
    subgraph IE ["Giai đoạn 1: Information Extraction"]
        NER
        NED
        RE
    end

    IE --> Fusion["<b>Giai đoạn 2: Knowledge Fusion</b><br/>Khử trùng lặp thực thể (Entity Alignment) & Lược đồ"]
    Fusion --> Store["<b>Giai đoạn 3: Knowledge Storage</b><br/>Lưu vào Neo4j hoặc Triplestore"]
    Store --> Reason["<b>Giai đoạn 4: Reasoning & Quality Check</b><br/>Suy luận logic & Dự đoán liên kết (KGE)"]
```

### 5.1. Nhận dạng thực thể tên riêng (Named Entity Recognition - NER)
* Nhiệm vụ: Xác định ranh giới từ và phân loại thực thể trong câu văn.
* Ví dụ: *"PGS. [Cao Tuấn Dũng]$_{\text{PER}}$ hiện công tác tại [Đại học Bách Khoa Hà Nội]$_{\text{ORG}}$."*
* Công nghệ:
  * Tiếng Việt: `PhoBERT-NER`, `VnCoreNLP`, hoặc dùng LLM prompting.
  * Tiếng Anh: `SpaCy`, `RoBERTa-NER`, `Stanza`.

### 5.2. Liên kết thực thể & Khử nhập nhằng (Entity Linking / Disambiguation - EL/NED)
* Nhiệm vụ: Một từ có thể có nhiều nghĩa, hoặc nhiều từ cùng trỏ về một thực thể. Phải liên kết chuỗi văn bản (mention) về một thực thể định danh duy nhất (Entity ID / URI).
* *Ví dụ bài toán đa nghĩa:*
  * Câu 1: *"Cổ phiếu [Apple] tăng kỷ lục"* $\rightarrow$ Liên kết với URI `wiki:Apple_Inc.`
  * Câu 2: *"Mỗi ngày ăn một quả [Apple] giúp bảo vệ sức khỏe"* $\rightarrow$ Liên kết với URI `wiki:Apple_(fruit)`

### 5.3. Trích xuất quan hệ (Relation Extraction - RE)
* Nhiệm vụ: Xác định mối quan hệ giữa cặp thực thể $(e_1, e_2)$ đã nhận diện.
* Các phương pháp:
  1. **Dựa trên mẫu luật (Rule/Pattern-based):** Hearst Patterns (ví dụ: *"X chẳng hạn như Y, Z"* $\implies$ `Y isA X`).
  2. **Học có giám sát (Supervised Learning):** Huấn luyện mô hình Transformer phân loại quan hệ (Relation Classification).
  3. **Giám sát từ xa (Distant Supervision):** Lấy các cặp thực thể đã có trong DBpedia/Wikidata, tự động gán nhãn câu văn trong văn bản thô để sinh tập huấn luyện quy mô lớn.
  4. **OpenIE (Open Information Extraction):** Trích xuất trực tiếp cụm động từ trong câu làm quan hệ mà không cần định nghĩa trước danh sách quan hệ cố định.

### 5.4. Hợp nhất tri thức (Knowledge Fusion)
* Dữ liệu từ nhiều nguồn khác nhau (báo điện tử, Wikipedia, CSDL nội bộ) sẽ gọi tên khác nhau:
  * Nguồn A: `Đại học Bách Khoa Hà Nội`
  * Nguồn B: `HUST`
  * Nguồn C: `Hanoi University of Science and Technology`
* **Thuật toán Entity Resolution**: Tính toán độ tương đồng xâu ký tự (Jaro-Winkler, Levenshtein), tương đồng lân cận đồ thị (Graph Neighborhood Similarity) và vector nhúng để gộp chúng thành một thực thể duy nhất:
  $$\text{ex:HUST} \quad \text{owl:sameAs} \quad \text{dbr:Hanoi\_University\_of\_Science\_and\_Technology}$$

---

## CHƯƠNG 6: NHÚNG ĐỒ THỊ TRI THỨC & SUY LUẬN (KGE)

Đây là **chủ đề cốt lõi nhất** trong nghiên cứu khoa học hiện đại về Knowledge Graph (được đăng tải nhiều nhất tại các hội nghị đỉnh cao như NeurIPS, ACL, EMNLP, KDD, AAAI).

### 6.1. Động lực: Tại sao phải "Nhúng" (Embedding)?
* Đồ thị tri thức thực tế có hàng triệu đỉnh, hàng tỷ cạnh, cấu trúc đồ thị là **biểu diễn rời rạc (symbolic & discrete)**.
* **Hạn chế của biểu diễn rời rạc:**
  1. Không đưa trực tiếp vào các mạng nơ-ron sâu (Deep Learning) được.
  2. Không giải quyết được vấn đề dữ liệu thưa thớt (Sparsity).
  3. Đồ thị thực tế luôn bị thiếu sót dữ liệu (Incomplete facts).
* **Mục tiêu của KGE:** Ánh xạ mỗi thực thể $e \in \mathcal{E}$ thành một vector $\mathbf{e} \in \mathbb{R}^d$ và mỗi quan hệ $r \in \mathcal{R}$ thành một vector $\mathbf{r} \in \mathbb{R}^d$ (hoặc ma trận $\mathbf{M}_r \in \mathbb{R}^{d \times d}$) trong không gian liên tục chiều thấp ($d \ll |\mathcal{E}|$), sao cho nếu bộ ba $(h, r, t)$ có thật thì điểm số chấm điểm $f_r(h, t)$ phải cao!

```mermaid
graph LR
    Graph["Đồ thị rời rạc<br/>Nodes & Edges"] --> KGE_Model["KGE Model<br/>(TransE, RotatE, ComplEx)"]
    KGE_Model --> VectorSpace["Không gian Vector liên tục<br/>h, r, t ∈ ℝᵈ"]
    VectorSpace --> LP["Link Prediction<br/>(h, r, ?) → Tìm t"]
```

### 6.2. Mô hình TransE (Bordes et al., NIPS 2013)
Mô hình mở đầu cho kỷ nguyên Translational Distance Models:

$$\mathbf{h} + \mathbf{r} \approx \mathbf{t}$$

* **Ý tưởng hình học:** Thực thể đầu $\mathbf{h}$ được dịch chuyển bởi vector quan hệ $\mathbf{r}$ để đi tới thực thể đích $\mathbf{t}$.
* **Hàm chấm điểm (Score function):**
  $$f_r(h, t) = -\|\mathbf{h} + \mathbf{r} - \mathbf{t}\|_{L_1 / L_2}$$
  *(Điểm càng gần 0 thì bộ ba càng có khả năng đúng).*
* **Hàm mất mát (Margin-based Ranking Loss):**
  $$\mathcal{L} = \sum_{(h, r, t) \in \mathcal{T}} \sum_{(h', r, t') \in \mathcal{T}'} \max\Big(0, \; \gamma - f_r(h, t) + f_r(h', t')\Big)$$
  Trong đó:
  * $\mathcal{T}$ là tập bộ ba đúng (Positive samples).
  * $\mathcal{T}'$ là tập bộ ba âm sinh ra ngẫu nhiên (Negative samples: thay $h$ hoặc $t$ bằng thực thể ngẫu nhiên).
  * $\gamma > 0$ là khoảng cách an toàn (margin).
* **Hạn chế chí mạng của TransE:**
  * **Quan hệ 1-N:** Ví dụ `isFatherOf`. Một người cha $h$ có nhiều con $t_1, t_2$. Vì $\mathbf{h} + \mathbf{r} \approx \mathbf{t}_1$ và $\mathbf{h} + \mathbf{r} \approx \mathbf{t}_2 \implies \mathbf{t}_1 \approx \mathbf{t}_2$ (Mô hình ép vector nhúng của hai người con phải trùng nhau!).
  * **Quan hệ đối xứng (Symmetric):** Nếu $h \xrightarrow{r} t$ và $t \xrightarrow{r} h \implies \mathbf{h} + \mathbf{r} = \mathbf{t}$ và $\mathbf{t} + \mathbf{r} = \mathbf{h} \implies \mathbf{r} = \mathbf{0}$ và $\mathbf{h} = \mathbf{t}$ (Vô nghĩa!).

### 6.3. Sự tiến hóa: TransH, TransR và RotatE
Để khắc phục điểm yếu của TransE:
1. **TransH (Wang et al., AAAI 2014):** Chiếu thực thể lên siêu phẳng đặc trưng cho từng quan hệ $\mathbf{w}_r$.
2. **TransR (Lin et al., AAAI 2015):** Chiếu thực thể từ không gian thực thể sang không gian quan hệ riêng thông qua ma trận biến đổi $\mathbf{M}_r$: $\mathbf{h}_r + \mathbf{r} \approx \mathbf{t}_r$.
3. **RotatE (Sun et al., ICLR 2019) - ĐỈNH CAO HỌC THUẬT:**
   * Thay vì phép tịnh tiến, RotatE định nghĩa quan hệ là **phép quay (Rotation)** trong không gian số phức $\mathbb{C}^d$:
     $$\mathbf{t} = \mathbf{h} \circ \mathbf{r} \quad \text{với } |r_i| = 1$$
   * Từng phần tử: $t_i = h_i e^{i \theta_{r, i}}$.
   * Giải quyết hoàn hảo toàn bộ các dạng quan hệ: **Symmetric, Antisymmetric, Inversion, và Composition**!

### 6.4. Các chỉ số đánh giá thực nghiệm (Evaluation Metrics)
Trong bài toán Link Prediction, người ta ẩn đi thực thể đích $(h, r, ?)$ và yêu cầu mô hình xếp hạng toàn bộ các thực thể trong đồ thị.
* **MR (Mean Rank):** Thứ hạng trung bình của thực thể đúng (Càng nhỏ càng tốt).
* **MRR (Mean Reciprocal Rank):** Nghịch đảo của thứ hạng trung bình:
  $$\text{MRR} = \frac{1}{|Q|} \sum_{i=1}^{|Q|} \frac{1}{\text{rank}_i}$$
  (Giá trị từ 0 đến 1, càng gần 1 càng xuất sắc).
* **Hits@K (với $K \in \{1, 3, 10\}$):** Tỷ lệ phần trăm các trường hợp mà câu trả lời đúng lọt vào Top-$K$ đề xuất đầu tiên.

---

## CHƯƠNG 7: KNOWLEDGE GRAPH TRONG KỶ NGUYÊN LLM & GRAPHRAG

Đây là vũ khí chiến lược nhất để bạn tạo ấn tượng với Thầy Dũng. Thầy Dũng làm về NLP và AI, chắc chắn thầy rất quan tâm đến việc **Làm thế nào để kết hợp Knowledge Graph với Large Language Models**.

### 7.1. Điểm yếu của LLM thuần túy và Naive RAG
1. **Ảo giác tri thức (Hallucination):** LLM sinh từ dựa trên xác suất thống kê $P(w_t | w_{<t})$, không có cơ chế "kiểm chứng sự thật".
2. **Naive RAG (RAG dựa trên Vector thông thường):**
   * Hoạt động: Cắt tài liệu thành các khối (chunks) 500 từ $\rightarrow$ Embed thành vector $\rightarrow$ Tìm Top-K đoạn gần nhất bằng Cosine Similarity.
   * **Điểm mù chí mạng:**
     * Mất liên kết giữa các tài liệu khác nhau.
     * **Không suy luận được đa bước (Multi-hop reasoning):** Nếu văn bản A nói *"Bác sĩ A là viện trưởng Viện B"*, và văn bản C nói *"Viện B phát minh ra thuốc C"*, khi hỏi: *"Thuốc C do ai lãnh đạo nghiên cứu?"*, Naive RAG hoàn toàn thất bại vì không chunk nào chứa cùng lúc các thông tin này!

### 7.2. GraphRAG: Cuộc cách mạng kết hợp KG + LLM
Mô hình GraphRAG (do Microsoft Research và cộng đồng công bố năm 2024) kết hợp sức mạnh biểu diễn đồ thị với LLM:

```mermaid
flowchart TD
    subgraph Build ["Pha 1: Xây dựng đồ thị từ tài liệu"]
        Docs["Tài liệu văn bản"] --> LLM_Ext["LLM trích xuất Entities & Relations"]
        LLM_Ext --> Graph["Đồ thị tri thức (Knowledge Graph)"]
        Graph --> Leiden["Thuật toán phân cụm đồ thị (Leiden Algorithm)"]
        Leiden --> Summary["Sinh bản tóm tắt các cụm cộng đồng (Community Summaries)"]
    end

    subgraph Query ["Pha 2: Truy vấn thông minh"]
        UserQ["Câu hỏi của người dùng"] --> Route{"Loại câu hỏi?"}
        Route -->|Câu hỏi toàn cục / Tổng quát| GlobalRAG["Truy xuất các Community Summaries"]
        Route -->|Câu hỏi cụ thể / Suy luận đa bước| LocalRAG["Truy xuất Node + Subgraph lân cận"]
        GlobalRAG --> FinalLLM["LLM tổng hợp câu trả lời kèm minh chứng"]
        LocalRAG --> FinalLLM
    end
```

### 7.3. Hai hướng kết hợp tương hỗ: "KG $\leftrightarrow$ LLM"
1. **KG for LLM (Đồ thị hỗ trợ Mô hình ngôn ngữ):**
   * KG làm cơ chế kiểm chứng (Fact-checking) để phát hiện ảo giác.
   * KG cung cấp tri thức miền có cấu trúc (Structured Domain Knowledge) trong các lĩnh vực khắt khe như Y tế, Pháp luật, Tài chính.
2. **LLM for KG (Mô hình ngôn ngữ hỗ trợ Đồ thị):**
   * Dùng LLM làm công cụ trích xuất tri thức zero-shot / few-shot để xây dựng KG tự động mà không cần gán nhãn thủ công hàng vạn mẫu dữ liệu.
   * Text-to-SPARQL / Text-to-Cypher: Cho phép người dùng bình thường hỏi bằng tiếng Việt tự nhiên, LLM chuyển đổi thành câu lệnh truy vấn đồ thị chuẩn xác.

---

## CHƯƠNG 8: THỰC HÀNH CODE PYTHON (HANDS-ON LAB)

Để chứng minh năng lực kỹ thuật, dưới đây là các đoạn code thực chiến bạn có thể chạy thử nghiệm ngay.

### 8.1. Thực hành với thư viện `rdflib` (Chuẩn W3C Semantic Web)
Cài đặt: `pip install rdflib`

```python
from rdflib import Graph, Literal, RDF, RDFS, Namespace, URIRef
from rdflib.namespace import XSD

# 1. Khởi tạo đồ thị
g = Graph()

# 2. Định nghĩa không gian tên (Namespaces)
HUST = Namespace("http://soict.hust.edu.vn/resource/")
SCHEMA = Namespace("http://schema.org/")

# 3. Tạo các thực thể và mối quan hệ
prof_dung = HUST["Cao_Tuan_Dung"]
soict = HUST["SoICT"]
hust_uni = HUST["HUST"]

# 4. Thêm các bộ ba (Subject, Predicate, Object)
g.add((prof_dung, RDF.type, SCHEMA.Person))
g.add((prof_dung, RDFS.label, Literal("Cao Tuấn Dũng", lang="vi")))
g.add((prof_dung, SCHEMA.worksFor, soict))

g.add((soict, RDF.type, SCHEMA.Organization))
g.add((soict, RDFS.label, Literal("Trường Công nghệ Thông tin và Truyền thông", lang="vi")))
g.add((soict, SCHEMA.parentOrganization, hust_uni))

g.add((hust_uni, RDF.type, SCHEMA.CollegeOrUniversity))
g.add((hust_uni, RDFS.label, Literal("Đại học Bách Khoa Hà Nội", lang="vi")))

# 5. Xuất ra định dạng Turtle (.ttl)
print("=== DỮ LIỆU ĐỒ THỊ DẠNG TURTLE ===")
print(g.serialize(format="turtle"))

# 6. Truy vấn bằng SPARQL: Tìm đơn vị công tác của Thầy Dũng
query = """
PREFIX schema: <http://schema.org/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?personName ?orgName WHERE {
    ?person rdfs:label ?personName .
    ?person schema:worksFor ?org .
    ?org rdfs:label ?orgName .
}
"""
print("=== KẾT QUẢ TRUY VẤN SPARQL ===")
qres = g.query(query)
for row in qres:
    print(f"Thực thể: {row.personName} -> Đơn vị: {row.orgName}")
```

### 8.2. Huấn luyện mô hình nhúng TransE với thư viện `pykeen`
Cài đặt: `pip install pykeen`

```python
from pykeen.pipeline import pipeline

# Huấn luyện mô hình TransE trên tập benchmark kinh điển Nations hoặc FB15k-237
result = pipeline(
    dataset='Nations',
    model='TransE',
    model_kwargs=dict(embedding_dim=50),
    training_kwargs=dict(num_epochs=100, use_tqdm=True),
    evaluation_kwargs=dict(use_tqdm=False)
)

# In kết quả đánh giá thực nghiệm
metrics = result.metric_results.to_dict()
print("Kết quả đánh giá Link Prediction:")
print(f"Mean Reciprocal Rank (MRR): {metrics.get('both.realistic.inverse_harmonic_mean_rank')}")
print(f"Hits@10: {metrics.get('both.realistic.hits_at_10')}")
```

---

## CHƯƠNG 9: BỘ CÂU HỎI THI VẤN ĐÁP NÂNG CAO VỚI GIẢNG VIÊN

Dưới đây là 5 câu hỏi học thuật mà các thầy cô có chuyên môn sâu về Kỹ thuật tri thức rất thích dùng để thử thách sinh viên:

### Câu 1: "Thế nào là Closed World Assumption (CWA) và Open World Assumption (OWA)?"
* **Trả lời chuẩn:**
  * **CWA (Giả định thế giới đóng - dùng trong CSDL quan hệ):** Bất kỳ điều gì không có trong CSDL thì đều được coi là **Sai (False)**. Ví dụ: Nếu bảng chuyến bay không có chuyến Hà Nội - Paris lúc 12h, hệ thống khẳng định là không có chuyến bay đó.
  * **OWA (Giả định thế giới mở - nền tảng của Semantic Web & Knowledge Graph):** Bất kỳ điều gì đồ thị chưa lưu thì coi là **Chưa biết (Unknown)**, không thể tùy tiện coi là Sai. Tri thức của nhân loại luôn mở rộng, việc đồ thị chưa có thông tin $X$ không có nghĩa là $X$ không tồn tại trong thực tế. Đây là lý do ta cần các bài toán suy luận (Reasoning) và hoàn thiện đồ thị (Knowledge Graph Completion).

### Câu 2: "Tại sao trong mô hình nhúng TransE, hàm chấm điểm lại dùng dấu âm: $f_r(h, t) = -\|\mathbf{h} + \mathbf{r} - \mathbf{t}\|$?"
* **Trả lời chuẩn:**
  * Dạ vì trong quy ước của Machine Learning, hàm mục tiêu thường muốn tối đa hóa điểm số (Score) của các mẫu đúng. Khoảng cách Euclid $\|\mathbf{h} + \mathbf{r} - \mathbf{t}\|$ càng nhỏ thì bộ ba càng đúng (khoảng cách lý tưởng bằng $0$). Bằng cách lấy dấu âm, khi khoảng cách tiến về $0$ thì điểm số sẽ đạt giá trị lớn nhất (tiến về $0$), các mẫu sai có khoảng cách lớn sẽ nhận điểm số âm rất thấp ạ.

### Câu 3: "Sự khác biệt giữa Link Prediction và Triple Classification là gì?"
* **Trả lời chuẩn:**
  * **Link Prediction:** Cho $(h, r, ?)$ hoặc $(?, r, t)$, mô hình phải xếp hạng và tìm kiếm thực thể còn thiếu trong toàn bộ tập $\mathcal{E}$ (bài toán ranking / retrieval).
  * **Triple Classification:** Cho một bộ ba hoàn chỉnh $(h, r, t)$, mô hình đóng vai trò là bộ phân loại nhị phân (Binary Classifier) để trả lời xem sự thật này là Đúng (True) hay Sai (False).

### Câu 4: "Reification trong RDF dùng để giải quyết vấn đề gì?"
* **Trả lời chuẩn:**
  * Dạ, chuẩn RDF nguyên bản chỉ hỗ trợ quan hệ nhị phân (Binary Relations) gồm 2 đỉnh và 1 cạnh: $(s, p, o)$. Nó không thể trực tiếp gán thuộc tính lên cạnh (như quan hệ đó xảy ra từ năm nào, độ tin cậy bao nhiêu).
  * Kỹ thuật **Reification** biến chính bộ ba đó thành một thực thể trung gian (Reified Statement) để từ đó có thể gắn thêm các thuộc tính khác. Hiện nay cộng đồng W3C đã chuẩn hóa giải pháp này bằng đặc tả **RDF-star ($\text{RDF}^*$)** ạ.

### Câu 5: "GraphRAG khác biệt gì lớn nhất so với Vector RAG khi xử lý câu hỏi phức tạp?"
* **Trả lời chuẩn:**
  * Dạ, Vector RAG chỉ tìm kiếm các đoạn văn cục bộ (Local context) có từ ngữ tương đồng với câu hỏi. Khi gặp câu hỏi tổng quát mang tính khái quát cao (ví dụ: *"Các chủ đề nghiên cứu chính của khoa trong 5 năm qua là gì?"*) hoặc câu hỏi suy luận bắc cầu qua nhiều tài liệu, Vector RAG hoàn toàn bị mù thông tin.
  * GraphRAG tổ chức đồ thị tri thức và dùng các thuật toán phân cụm cộng đồng (như Leiden algorithm) để tóm tắt tri thức ở từng cấp độ phân cấp, giúp trả lời xuất sắc cả câu hỏi toàn cục (Global Sensemaking) lẫn câu hỏi truy vết đa bước ạ.

---

> [!TIP]
> **Lời khuyên trước buổi gặp tối Thứ 4:**
> Bạn không cần phải nói hết tất cả các lý thuyết hàn lâm trên. Điều quan trọng nhất là bạn **nắm vững bản chất** để khi thầy nhắc đến bất kỳ từ khóa nào (*Ontology, TBox/ABox, SPARQL, KGE, Link Prediction, GraphRAG*), bạn đều hiểu thầy đang nói về phần nào trong bức tranh toàn cảnh! Chúc bạn tự tin và thành công!
