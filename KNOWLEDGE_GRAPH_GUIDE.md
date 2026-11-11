# CẨM NANG CHUẨN BỊ BUỔI HỌP ONLINE VÀ NẮM VỮNG KIẾN THỨC KNOWLEDGE GRAPH
> **Giảng viên hướng dẫn dự kiến:** PGS. TS. Cao Tuấn Dũng (*Phó Hiệu trưởng Trường CNTT&TT - ĐHBK Hà Nội*)  
> **Sinh viên:** Nguyễn Hoàng Gia Minh (MSSV: 20235532)  
> **Thời gian dự kiến:** Tối Thứ 4 (16/09/2026)  
> **Chủ đề nghiên cứu:** Knowledge Graph (Đồ thị tri thức) & Các bài toán liên quan (NLP/AI)

---

## PHẦN 1: KỊCH BẢN VÀ CHIẾN LƯỢC BUỔI GẶP ONLINE (MEETING SCRIPT)

### 1. Mục tiêu cốt lõi của buổi gặp
1. **Tạo ấn tượng xuất sắc ban đầu**: Thể hiện là sinh viên chủ động, nghiêm túc, đã đọc và tìm hiểu bài bản ngay sau khi nhận được email của thầy.
2. **Tiết kiệm thời gian cho thầy**: Thầy Dũng là lãnh đạo trường, lịch trình rất bận rộn. Bạn cần báo cáo gãy gọn, ngắn gọn, súc tích (dưới 3-5 phút cho phần tự giới thiệu và báo cáo kết quả tìm hiểu).
3. **Chốt bài toán / định hướng cụ thể**: Lắng nghe bài toán thầy muốn giao hoặc xin tài liệu nghiên cứu/dataset để bắt tay vào làm ngay.
4. **Xác lập quy trình làm việc**: Thống nhất kênh trao đổi (Email, Zalo/Teams/Slack), lịch họp định kỳ (hàng tuần/2 tuần).

---

### 2. Kịch bản chi tiết từng giai đoạn (15 – 25 phút)

```mermaid
journey
    title Tiến trình buổi gặp online với Thầy Cao Tuấn Dũng
    section Mở đầu (2 phút)
      Chào hỏi lễ phép & Cảm ơn thầy: 5: Minh
      Xác nhận âm thanh, hình ảnh: 4: Minh
    section Báo cáo chủ động (3-5 phút)
      Tóm tắt những gì đã tìm hiểu về KG: 5: Minh
      Bản chất SPO, Ontology, Pipeline, GraphRAG: 5: Minh
    section Lắng nghe định hướng (5-10 phút)
      Thầy chia sẻ đề tài & yêu cầu của Lab/Khoa: 5: Thầy
      Minh ghi chép cẩn thận: 5: Minh
    section Trao đổi & Hỏi đáp (3-5 phút)
      Đặt 2-3 câu hỏi thông minh, đúng trọng tâm: 5: Minh
    section Kết thúc (2 phút)
      Tổng hợp Action Items cho tuần tới: 5: Minh
      Cảm ơn và chào thầy: 5: Minh
```

#### Giai đoạn 1: Mở đầu & Chào hỏi (1 – 2 phút)
* **Tác phong:** Vào phòng họp sớm 3–5 phút, bật camera, góc quay sáng sủa, trang phục gọn gàng, micro rõ ràng.
* **Lời thoại mẫu:**
  > *"Em chào Thầy ạ! Em là Gia Minh, sinh viên K68 (hoặc lớp/khóa của bạn). Trước hết, em rất cảm ơn Thầy đã dành thời gian buổi tối quý báu hôm nay để gặp em trao đổi online ạ. Thầy có nghe rõ tiếng của em không ạ?"*

#### Giai đoạn 2: Báo cáo chủ động theo đúng gợi ý của thầy (3 – 4 phút)
* **Mục tiêu:** Thầy từng nhắn: *"Trong thời gian này em tranh thủ lên youtube, google tìm hiểu trước về Knowledge Graph, các khái niệm cơ bản."* Hãy chứng minh bạn đã làm xuất sắc điều này!
* **Lời thoại mẫu:**
  > *"Thưa Thầy, sau khi nhận được email hướng dẫn của Thầy, trong 2 ngày qua em đã chủ động tìm hiểu kỹ về Knowledge Graph. Em xin phép báo cáo ngắn gọn với Thầy trong khoảng 2 phút những nội dung em đã nắm được ạ:*
  > 
  > *1. **Về bản chất và biểu diễn:** Đồ thị tri thức biểu diễn thế giới thực dưới dạng mạng lưới ngữ nghĩa gồm các Thực thể (Entities), Khái niệm (Concepts) và Mối quan hệ (Relations), chuẩn hóa qua các bộ ba (Subject - Predicate - Object / SPO). Về mặt biểu diễn chuẩn W3C, có tầng Schema/Ontology dùng RDF/OWL và tầng dữ liệu thực tế (ABox).*
  > 
  > *2. **Về pipeline xây dựng KG:** Em đã tìm hiểu quy trình đi từ Trích xuất thông tin (NER, Entity Linking, Relation Extraction) -> Hợp nhất tri thức (Knowledge Fusion/Deduplication) -> Lưu trữ trên Triplestore (như Jena, Virtuoso) hoặc Property Graph (như Neo4j).*
  > 
  > *3. **Về các kỹ thuật nâng cao:** Em đã xem qua về Knowledge Graph Embedding (các mô hình như TransE, RotatE phục vụ Link Prediction) và đặc biệt là xu hướng kết hợp Knowledge Graph với Large Language Models hiện nay như **GraphRAG** nhằm khắc phục ảo giác (hallucination) và hỗ trợ suy luận logic phức tạp.*
  > 
  > *Em rất hào hứng với hướng nghiên cứu này và hôm nay rất mong được lắng nghe định hướng, bài toán cụ thể mà Thầy muốn giao cho em ạ."*

> [!TIP]
> Đoạn phát biểu trên chỉ mất khoảng 90 giây nhưng sẽ lập tức cho thầy thấy: Bạn tiếp thu rất nhanh, có tư duy hệ thống, biết phân biệt tầng lý thuyết và tầng ứng dụng hiện đại!

#### Giai đoạn 3: Lắng nghe thầy định hướng (5 – 10 phút)
* Chuẩn bị sẵn sổ tay hoặc ứng dụng ghi chú.
* Khi thầy nói: Gật đầu lắng nghe, ghi chép lại các từ khóa quan trọng (tên bài toán, tên mô hình, domain dữ liệu: y tế, giáo dục, pháp luật, báo chí...).
* Nếu có chỗ chưa rõ, chờ thầy dứt lời rồi mới hỏi lại một cách khiêm tốn.

#### Giai đoạn 4: Đặt câu hỏi thông minh (Smart Questions) (3 – 5 phút)
Chọn lọc 2 – 3 câu hỏi phù hợp nhất trong danh sách sau:
1. **Về bài toán & Miền dữ liệu:**
   > *"Thưa Thầy, đối với đề tài này thì miền ứng dụng cụ thể (Domain) mà Thầy định hướng cho em là gì ạ? (Ví dụ: Y tế, văn bản luật tiếng Việt, hay dữ liệu học thuật...)"*
2. **Về dữ liệu & Baseline:**
   > *"Thưa Thầy, hướng này hiện tại Lab mình đã có sẵn dataset hoặc các baseline/nghiên cứu của các anh chị khóa trước chưa ạ, hay em sẽ bắt đầu từ bước thu thập và tiền xử lý dữ liệu mới ạ?"*
3. **Về tài liệu đọc tiếp theo:**
   > *"Thầy có thể gợi ý cho em 1-2 bài báo (papers) hoặc tài liệu quan trọng mà em nên đọc kỹ trong tuần này để bám sát định hướng của Thầy không ạ?"*
4. **Về phương thức làm việc:**
   > *"Dạ thưa Thầy, em xin phép hỏi thêm về tiến độ làm việc: Thầy muốn em báo cáo tiến độ định kỳ theo tuần hay 2 tuần một lần qua email/họp lab ạ?"*

#### Giai đoạn 5: Kết thúc & Tổng kết hành động (Action Items) (2 phút)
* **Mục tiêu:** Không để buổi họp kết thúc một cách mơ hồ. Tóm tắt lại đầu việc cần làm.
* **Lời thoại mẫu:**
  > *"Em cảm ơn Thầy rất nhiều vì những định hướng rất rõ ràng hôm nay. Để đảm bảo em nắm đúng ý Thầy, em xin phép tóm tắt các đầu việc em cần triển khai từ ngày mai:*
  > *1. Đọc bài báo/tài liệu X mà Thầy vừa chỉ dẫn.*
  > *2. Tìm hiểu và thử nghiệm công cụ / baseline Y trên tập dữ liệu Z.*
  > *3. Thứ ... tuần sau em sẽ gửi email báo cáo tiến độ tóm tắt những gì đã làm được cho Thầy ạ.*
  > 
  > *Em chúc Thầy buổi tối vui vẻ và nhiều sức khỏe. Em cảm ơn Thầy ạ!"*

---

### 3. Bộ câu hỏi "Sát hạch" thầy có thể hỏi và cách trả lời xuất sắc

| Câu hỏi của Thầy | Trọng tâm cần trả lời | Câu trả lời mẫu súc tích |
| :--- | :--- | :--- |
| **"Tại sao lại cần Knowledge Graph mà không dùng Database quan hệ (SQL)?"** | Biểu diễn ngữ nghĩa linh hoạt, liên kết đa chiều, suy luận được tri thức ẩn. | *"Thưa Thầy, CSDL quan hệ có schema cố định, rất khó biểu diễn các mối quan hệ thực thể phức tạp, đa dạng và biến đổi liên tục. Nếu quan hệ nhiều-nhiều sâu thì truy vấn JOIN rất nặng. Knowledge Graph vừa linh hoạt về cấu trúc, vừa mang tính ngữ nghĩa (Semantics) và cho phép máy tính suy luận (Reasoning) ra các tri thức mới chưa từng được lưu cứng."* |
| **"Knowledge Graph khác Graph Database (như Neo4j) ở điểm nào?"** | KG là mô hình khái niệm / ngữ nghĩa (Concept/Semantics), Graph DB là công nghệ lưu trữ vật lý (Storage). | *"Dạ thưa Thầy, Graph Database (như Neo4j) là một hệ quản trị CSDL vật lý tối ưu cho đồ thị. Còn Knowledge Graph là một hệ thống tri thức hoàn chỉnh, gồm cả dữ liệu thực thể, quan hệ và tầng bản thể học (Ontology/Schema) quy định ý nghĩa và quy tắc suy luận logic. Ta có thể dùng Graph DB để lưu trữ KG."* |
| **"Bộ ba (Triple) trong KG gồm những thành phần gì?"** | Subject - Predicate - Object (SPO). | *"Dạ, một bộ ba gồm Chủ thể (Subject), Vị từ/Thuộc tính quan hệ (Predicate), và Đối thể/Giá trị (Object) – tương ứng với ký hiệu toán học $(h, r, t)$ (head, relation, tail). Ví dụ: `(HUST, locatedIn, Hanoi)` ạ."* |
| **"Em biết gì về Ontology?"** | Ontology là bộ khung khái niệm (TBox), định nghĩa các Class, Property và luật suy luận. | *"Dạ, Ontology đóng vai trò như 'lược đồ ngữ nghĩa' (Schema) của KG. Nó định nghĩa các lớp (Classes), phân cấp lớp (Taxonomy), các thuộc tính (Properties) và các ràng buộc logic (như tính chất đối xứng, bắc cầu, nghịch đảo) để máy tính hiểu được quy tắc của thế giới tri thức đó."* |
| **"Thời nay LLM mạnh như vậy rồi, Knowledge Graph còn có giá trị gì không?"** | Bổ trợ lẫn nhau: LLM mạnh ngôn ngữ tự nhiên nhưng hay ảo giác (Hallucination); KG chính xác, minh bạch, suy luận có căn cứ (GraphRAG). | *"Dạ đây là chủ đề rất 'nóng' hiện nay ạ! LLM rất mạnh về hiểu ngôn ngữ nhưng mắc bệnh ảo giác và khó kiểm chứng nguồn gốc. Khi kết hợp với KG (tiêu biểu là GraphRAG), KG đóng vai trò là 'nguồn chân lý' (Ground Truth) có cấu trúc, giúp cung cấp context chính xác, hỗ trợ suy luận đa bước (multi-hop) và giải thích được kết quả cho LLM ạ."* |

---

## PHẦN 2: BÀI GIẢNG CẤP TỐC – NẮM VỮNG BẢN CHẤT KNOWLEDGE GRAPH

### CHƯƠNG 1: BẢN CHẤT CỦA KNOWLEDGE GRAPH (TỔNG QUAN)

#### 1. Định nghĩa
Knowledge Graph (Đồ thị tri thức - KG) là một mạng lưới ngữ nghĩa biểu diễn các thực thể trong thế giới thực và các mối quan hệ đa chiều giữa chúng dưới dạng đồ thị có hướng, có nhãn (Directed Labeled Graph).

Thuật ngữ này được Google phổ biến mạnh mẽ từ năm 2012 với khẩu hiệu nổi tiếng:
> **"Things, not strings"** (Thực thể chứ không phải chuỗi ký tự rời rạc).
> *Thay vì hiểu từ khóa "Bách Khoa Hà Nội" chỉ là một chuỗi văn bản 16 ký tự, máy tính hiểu đó là một Thực thể kiểu `University`, tọa lạc tại `Hà Nội`, có ngày thành lập là `1956`, hiệu trưởng là ai, trực thuộc Bộ GD&ĐT...*

#### 2. Cấu trúc cơ bản: Bộ ba tri thức (Knowledge Triple)
Mọi tri thức trong KG đều được phân rã thành các bộ ba:
$$\text{Triple} = (h, r, t) \quad \text{hoặc} \quad (s, p, o)$$
- **$h$ (Head / Subject)**: Thực thể chủ (Ví dụ: `PGS. Cao Tuấn Dũng`)
- **$r$ (Relation / Predicate)**: Mối quan hệ ngữ nghĩa (Ví dụ: `isViceDeanOf`)
- **$t$ (Tail / Object)**: Thực thể đích hoặc Giá trị cụ thể (Ví dụ: `SoICT_HUST`)

```mermaid
graph LR
    H["Head / Subject<br/><b>PGS. Cao Tuấn Dũng</b>"] -->|Relation / Predicate<br/><b>isViceDeanOf</b>| T["Tail / Object<br/><b>SoICT_HUST</b>"]
    T -->|subOrganizationOf| U["Tail / Object<br/><b>HUST</b>"]
    U -->|locatedIn| HN["Tail / Object<br/><b>Hanoi</b>"]
    H -->|researchInterest| AI["Tail / Object<br/><b>Artificial Intelligence</b>"]
```

---

### CHƯƠNG 2: KIẾN TRÚC 2 TẦNG (SCHEMA LAYER & DATA LAYER)

Trong Knowledge Engineering, tri thức được phân chia thành 2 hộp kinh điển:

```mermaid
graph TD
    subgraph TBox ["TBox (Terminological Box) - Schema / Ontology Layer"]
        C1["Class: Person"]
        C2["Class: Organization"]
        C3["Class: University"]
        P1["Property: affiliatedWith (Domain: Person, Range: Organization)"]
        C3 -->|subClassOf| C2
    end
    
    subgraph ABox ["ABox (Assertion Box) - Instance / Data Layer"]
        I1["Instance: Cao_Tuan_Dung"]:::inst
        I2["Instance: SoICT_HUST"]:::inst
        I3["Instance: HUST"]:::inst
        I1 -->|rdf:type| C1
        I2 -->|rdf:type| C2
        I3 -->|rdf:type| C3
        I1 -->|affiliatedWith| I2
    end
    
    classDef inst fill:#e1f5fe,stroke:#0288d1,stroke-width:2px;
```

1. **TBox (Terminological Box) – Tầng Bản thể học (Ontology / Schema)**:
   - Quy định khái niệm trừu tượng: Lớp (Class), Thuộc tính (Property), Ràng buộc (Axioms/Constraints).
   - Ví dụ: `Professor` là một `Person`; `University` là một `Organization`. Thuộc tính `teachAt` phải nối từ `Person` sang `Organization`.
2. **ABox (Assertion Box) – Tầng Thực thể (Instance / Fact)**:
   - Chứa dữ liệu cụ thể trong thế giới thực.
   - Ví dụ: `Cao_Tuan_Dung` (thực thể cụ thể của lớp `Person`), `HUST` (thực thể cụ thể của `University`).

---

### CHƯƠNG 3: BỘ TIÊU CHUẨN SEMANTIC WEB CỦA W3C

Khi nghiên cứu về Knowledge Graph trong môi trường học thuật (đặc biệt là với các thầy cô chuyên ngành Kỹ thuật tri thức như Thầy Dũng), bạn **bắt buộc** phải biết các chuẩn của W3C:

```mermaid
flowchart TB
    SPARQL["SPARQL (Query Language)"]
    OWL["OWL (Web Ontology Language - Reasoning)"]
    RDFS["RDF Schema (Taxonomy & Vocabularies)"]
    RDF["RDF (Data Model - SPO Triples)"]
    URI["URI / IRI (Unique Identification)"]
    
    URI --> RDF --> RDFS --> OWL --> SPARQL
```

1. **URI / IRI (Internationalized Resource Identifier)**:
   - Mọi thực thể và thuộc tính đều có một định danh URL duy nhất toàn cầu để không bị nhầm lẫn.
   - Ví dụ: `http://soict.hust.edu.vn/resource/Cao_Tuan_Dung`.
2. **RDF (Resource Description Framework)**:
   - Mô hình dữ liệu chuẩn dạng bộ ba: `(Subject, Predicate, Object)`.
   - Có nhiều định dạng serialize RDF: Turtle (`.ttl`), N-Triples (`.nt`), RDF/XML, JSON-LD.
3. **RDFS (RDF Schema)**:
   - Cung cấp từ vựng cơ bản để phân loại: `rdfs:subClassOf`, `rdfs:subPropertyOf`, `rdfs:domain`, `rdfs:range`.
4. **OWL (Web Ontology Language)**:
   - Mạnh hơn RDFS rất nhiều, dựa trên toán học **Description Logics (Logic mô tả)**.
   - Cho phép định nghĩa các tính chất suy luận toán học:
     - **SymmetricProperty**: $A \xrightarrow{marriedTo} B \implies B \xrightarrow{marriedTo} A$.
     - **TransitiveProperty**: $A \xrightarrow{subOrgOf} B \land B \xrightarrow{subOrgOf} C \implies A \xrightarrow{subOrgOf} C$.
     - **InverseOf**: `hasParent` là nghịch đảo của `hasChild`.
     - **equivalentClass**, **disjointWith**...
5. **SPARQL**:
   - Ngôn ngữ truy vấn chuẩn cho RDF Triplestore (tương tự như SQL cho bảng).
   - Ví dụ truy vấn SPARQL:
     ```sparql
     SELECT ?person ?lab WHERE {
       ?person rdf:type :Professor .
       ?person :leadsLab ?lab .
       ?lab :locatedAt :HUST .
     }
     ```

---

### CHƯƠNG 4: QUY TRÌNH XÂY DỰNG KNOWLEDGE GRAPH (KG CONSTRUCTION PIPELINE)

Để xây dựng một Knowledge Graph từ văn bản thô (Unstructured Text) hoặc dữ liệu bán cấu trúc, quy trình tiêu chuẩn gồm 4 giai đoạn:

```mermaid
graph LR
    Raw["Văn bản thô<br/>(Text / Documents)"] --> IE["1. Information Extraction<br/>(NER + EL + RE)"]
    IE --> KF["2. Knowledge Fusion<br/>(Deduplication / Alignment)"]
    KF --> Storage["3. Storage<br/>(Triplestore / Property Graph)"]
    Storage --> Reasoning["4. Reasoning & Application<br/>(KGE / GraphRAG / QA)"]
```

#### Bước 1: Trích xuất thông tin (Information Extraction - IE)
- **NER (Named Entity Recognition - Nhận dạng thực thể tên riêng)**: Phát hiện các đoạn văn bản chỉ người, địa điểm, tổ chức, mã bệnh, v.v. (dùng PhoBERT cho tiếng Việt, RoBERTa, SpaCy hoặc LLM prompting).
- **Entity Linking / Disambiguation (Liên kết thực thể)**: Phân giải sự mập mờ từ ngữ.
  - *Ví dụ:* Từ "Apple" trong câu "Tôi ăn một quả Apple" là trái cây; còn trong "Apple ra mắt iPhone" là tập đoàn công nghệ (liên kết về entity URI `dbpedia.org/resource/Apple_Inc.`).
- **Relation Extraction (RE - Trích xuất quan hệ)**: Dự đoán loại quan hệ giữa 2 thực thể đã nhận diện trong câu.

#### Bước 2: Hợp nhất tri thức (Knowledge Fusion)
- Dữ liệu thu thập từ nhiều nguồn (Wikipedia, báo chí, database nội bộ) sẽ bị trùng lặp hoặc mâu thuẫn.
- **Entity Resolution / Deduplication**: Nhận biết `HUST`, `Đại học Bách Khoa Hà Nội`, `Hanoi University of Science and Technology` thực chất là cùng một thực thể duy nhất.
- **Schema Alignment**: Đồng bộ tên các thuộc tính giữa các nguồn.

#### Bước 3: Lưu trữ & Quản lý (KG Storage)
Có 2 trường phái lưu trữ chính:
1. **RDF Triplestores** (Thiên về chuẩn Semantic Web, Ontology & Logic Reasoning):
   - Công cụ: **Apache Jena**, **OpenLink Virtuoso**, **Ontotext GraphDB**.
   - Ngôn ngữ truy vấn: **SPARQL**.
2. **Property Graph Databases** (Thiên về hiệu năng duyệt đồ thị, thuật toán đồ thị công nghiệp):
   - Công cụ: **Neo4j**, **Amazon Neptune**, **Memgraph**.
   - Mô hình: Node và Edge có thể gán nhãn (Label) và chứa các cặp Key-Value (Properties).
   - Ngôn ngữ truy vấn: **Cypher**.

---

### CHƯƠNG 5: NHÚNG ĐỒ THỊ TRI THỨC (KNOWLEDGE GRAPH EMBEDDINGS - KGE)

Đây là mảng nghiên cứu cốt lõi mà các thầy cô AI/Data Mining rất hay cho sinh viên làm trong Project 3 và Khóa luận!

#### 1. Bài toán
KG dạng đồ thị rời rạc rất khó đưa trực tiếp vào mạng nơ-ron sâu.  
**Mục tiêu của KGE**: Chiếu các Thực thể ($e \in \mathcal{E}$) và Quan hệ ($r \in \mathcal{R}$) vào không gian vector liên tục chiều thấp ($\mathbb{R}^d$), sao cho cấu trúc ngữ nghĩa ban đầu được bảo toàn.

#### 2. Ứng dụng chính: Link Prediction / KG Completion
Dự đoán mối liên kết bị thiếu trong đồ thị: Cho $(h, r, ?)$ hãy tìm thực thể $t$ có xác suất cao nhất. (Ví dụ: `(Gia_Minh, interestedIn, ?)`).

#### 3. Các nhóm mô hình tiêu biểu:

```mermaid
graph TD
    KGE["Knowledge Graph Embedding Models"]
    KGE --> Trans["Translational Distance Models<br/>(Dựa trên phép tịnh tiến)"]
    KGE --> Bilinear["Semantic Matching Models<br/>(Dựa trên tích vô hướng / bilinear)"]
    KGE --> GNN["Graph Neural Networks<br/>(R-GCN, CompGCN)"]
    
    Trans --> T1["<b>TransE (2013)</b>: h + r ≈ t"]
    Trans --> T2["<b>TransH, TransR</b>: Chiếu lên siêu phẳng / không gian quan hệ"]
    Trans --> T3["<b>RotatE (2019)</b>: Quan hệ là phép quay trong không gian số phức"]
    
    Bilinear --> B1["<b>DistMult</b>: Ma trận đường chéo"]
    Bilinear --> B2["<b>ComplEx</b>: Nhúng vào không gian số phức"]
```

- **TransE (Bordes et al., 2013)**:
  - Ý tưởng cơ bản nhất: Nếu $(h, r, t)$ đúng thì vector nhúng $\mathbf{h} + \mathbf{r} \approx \mathbf{t}$.
  - Hàm chấm điểm: $f_r(h, t) = -\|\mathbf{h} + \mathbf{r} - \mathbf{t}\|_{L_1/L_2}$.
  - Nhược điểm: Xử lý kém quan hệ 1-N, N-1, N-N và quan hệ đối xứng.
- **RotatE (Sun et al., 2019)**:
  - Coi quan hệ $\mathbf{r}$ là một phép quay (Hadamard product) giữa $\mathbf{h}$ và $\mathbf{t}$ trong không gian số phức: $\mathbf{t} = \mathbf{h} \circ \mathbf{r}$, với $|r_i| = 1$.
  - Giải quyết xuất sắc các tính chất đối xứng, phản xạ, bắc cầu, nghịch đảo!

---

### CHƯƠNG 6: XU HƯỚNG ĐỈNH CAO HIỆN NAY – GRAPHRAG (KG + LLM)

Nếu trong buổi họp bạn nhắc đến khái niệm này, thầy sẽ đánh giá bạn có tầm nhìn cập nhật công nghệ mới nhất thế giới:

```mermaid
flowchart TD
    subgraph Traditional_RAG ["RAG Truyền thống (Vector Search thuần)"]
        Query1["User Query"] --> VectorSearch["Embed query & Cosine Similarity"]
        VectorSearch --> Chunks["Lấy Top-K text chunks rời rạc"]
        Chunks --> LLM1["LLM sinh câu trả lời"]
        style Chunks fill:#ffebee,stroke:#c62828
    end
    
    subgraph Graph_RAG ["GraphRAG (Vector Search + Knowledge Graph)"]
        Query2["User Query"] --> EntityLink["Nhận diện thực thể trong câu hỏi"]
        EntityLink --> GraphTraversal["Duyệt quan hệ đồ thị (1-hop, 2-hop, Community)"]
        GraphTraversal --> Subgraph["Trích xuất Subgraph ngữ nghĩa liên kết chặt chẽ"]
        Subgraph --> LLM2["LLM suy luận đa bước & sinh câu trả lời chính xác"]
        style Subgraph fill:#e8f5e9,stroke:#2e7d32
    end
```

- **Vấn đề của RAG truyền thống**: Chia nhỏ văn bản thành các đoạn (chunks) 500 từ rồi tìm kiếm vector. Nó chỉ tìm được các đoạn giống về mặt câu chữ bề mặt, nhưng **mất liên kết ngữ nghĩa liên đoạn văn** và **không suy luận được quan hệ đa bước (multi-hop reasoning)**.
- **Ưu thế của GraphRAG**:
  1. **Hiểu ngữ cảnh toàn cục (Global Context)**: Kết nối thông tin giữa các tài liệu khác nhau thông qua các thực thể chung.
  2. **Suy luận nhiều bước (Multi-hop Reasoning)**: Trả lời được các câu hỏi kiểu: *"Bác sĩ điều trị cho bệnh nhân X từng công tác tại viện nghiên cứu nào do ai thành lập?"* (vượt qua 3-4 liên kết trên đồ thị).
  3. **Giảm thiểu ảo giác (Zero Hallucination)**: Mọi thông tin đưa vào Prompt đều có chứng cứ xác thực dạng bộ ba rõ ràng.

---

### CHƯƠNG 7: TOOLBOX CẦN BIẾT ĐỂ THỰC HÀNH (STACK CÔNG NGHỆ)

1. **Thư viện Python**:
   - `rdflib`: Thư viện chuẩn làm việc với RDF, OWL, parse Turtle/XML, query SPARQL bằng Python.
   - `pykeen`: Thư viện toàn diện nhất để huấn luyện các mô hình Knowledge Graph Embeddings (TransE, RotatE, ComplEx...).
   - `torch_geometric` (PyG): Dùng nếu làm về Graph Neural Networks (GNN, RGCN).
   - `networkx`: Vẽ đồ thị, tính toán các chỉ số mạng (PageRank, Centrality, Community Detection).
   - `spacy` / `transformers`: Xử lý ngôn ngữ tự nhiên để trích xuất thực thể và quan hệ.
2. **Hệ quản trị & Công cụ trực quan**:
   - **Protégé** (Đại học Stanford phát triển): Công cụ GUI mã nguồn mở chuẩn mực số 1 thế giới để thiết kế Ontology (.owl). Thầy cô SoICT hầu như đều biết và từng dùng Protégé.
   - **Neo4j Desktop & Neo4j Bloom**: Hệ quản trị đồ thị trực quan và phổ biến nhất trong công nghiệp.
   - **Apache Jena Fuseki**: Server SPARQL endpoint tiêu chuẩn.

---

## PHẦN 3: CHECKLIST HÀNH ĐỘNG TỪ NAY ĐẾN TỐI THỨ 4

- [ ] **Bước 1:** Đọc kỹ tài liệu này 2 lần, nắm chắc 5 khái niệm: *Triple (SPO), Ontology vs Instance (TBox vs ABox), OWL/SPARQL, KGE (TransE/RotatE), GraphRAG*.
- [ ] **Bước 2:** Xem 1-2 video ngắn trực quan trên YouTube (Ví dụ gõ tìm kiếm: *"What is a Knowledge Graph"*, *"Knowledge Graph Embeddings explained"*).
- [ ] **Bước 3:** Luyện tập kịch bản nói ở Phần 1 (tự nói trước gương hoặc ghi âm lại 2 phút giới thiệu bản thân và báo cáo những gì đã tìm hiểu).
- [ ] **Bước 4:** Kiểm tra thiết bị: Tai nghe, webcam, micro, đường truyền internet ổn định trước giờ hẹn 15 phút.
- [ ] **Bước 5:** Chuẩn bị sẵn một cuốn sổ tay và bút (hoặc ứng dụng Note) để sẵn sàng ghi lại mọi lời dặn của thầy Dũng.
