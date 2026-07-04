# Mini Compiler - Implementasi Konstruksi If-Else

## Deskripsi

Project ini merupakan implementasi sederhana dari konsep **Mini Compiler** menggunakan bahasa **Python**. Program ini mensimulasikan proses dasar yang dilakukan oleh compiler terhadap sebuah konstruksi percabangan **if-else**.

Tahapan compiler yang diimplementasikan meliputi:

- Lexical Analysis (Tokenizing)
- Syntax Analysis (Parsing & AST)
- Semantic Analysis
- Three Address Code (TAC) Generation

Project ini dibuat sebagai tugas mata kuliah **Compiler**.

---

# Tujuan

Tujuan dari project ini adalah:

- Memahami cara kerja compiler.
- Mengimplementasikan proses lexical analysis.
- Mengimplementasikan syntax analysis menggunakan Abstract Syntax Tree (AST).
- Melakukan semantic checking sederhana.
- Menghasilkan Three Address Code (TAC).

---

# Struktur Project

```
MiniCompiler/
│
├── compiler.py
├── lexer.py
├── parser.py
├── semantic.py
├── tac.py
├── contoh_input.txt
└── README.md
```

---

# Penjelasan File

### compiler.py

File utama yang menjalankan seluruh proses compiler.

---

### lexer.py

Melakukan proses **Lexical Analysis**.

Tugasnya adalah membaca source code kemudian mengubahnya menjadi token.

Contoh token:

```
IF
LPAREN
IDENTIFIER
NUMBER
SEMICOLON
```

---

### parser.py

Melakukan proses **Syntax Analysis**.

Parser membangun struktur **Abstract Syntax Tree (AST)** dari token yang dihasilkan lexer.

Contoh AST:

```
IF
├── Condition : x > 5
├── True      : y = 10
└── False     : y = 20
```

---

### semantic.py

Melakukan pengecekan semantik.

Contoh pengecekan:

- Variabel telah dideklarasikan
- Tidak terdapat kesalahan penggunaan variabel

---

### tac.py

Menghasilkan **Three Address Code (TAC)**.

Contoh output:

```
t1 = x > 5
ifFalse t1 goto L1
y = 10
goto L2
L1:
y = 20
L2:
```

---

### contoh_input.txt

Berisi source code yang akan diproses compiler.

Contoh:

```c
if(x>5){
y=10;
}else{
y=20;
}
```

---

# Grammar (BNF)

```
<program> ::= <if_stmt>

<if_stmt> ::= "if" "(" <condition> ")" "{"
               <statement>
             "}"
             "else"
             "{"
               <statement>
             "}"

<condition> ::= <identifier> ">" <number>

<statement> ::= <identifier> "=" <number> ";"

<identifier> ::= letter(letter|digit)*

<number> ::= digit+
```

---

# Cara Menjalankan Program

## 1. Pastikan Python sudah terinstall

Cek versi Python:

```bash
python --version
```

---

## 2. Jalankan program

```bash
python compiler.py
```

atau

```bash
py compiler.py
```

---

# Contoh Output

```
===== SOURCE CODE =====

if(x>5){
y=10;
}else{
y=20;
}

===== LEXICAL ANALYSIS =====

(IF, if)
(LPAREN, ()
(ID, x)
(OP, >)
(NUMBER, 5)

===== ABSTRACT SYNTAX TREE =====

IF
├── Condition : x > 5
├── True      : y = 10
└── False     : y = 20

===== SEMANTIC ANALYSIS =====

Variabel x valid

===== THREE ADDRESS CODE =====

t1 = x > 5
ifFalse t1 goto L1
y = 10
goto L2
L1:
y = 20
L2:
```

---

# Teknologi yang Digunakan

- Python 3.x
- Visual Studio Code

---

# Hasil Implementasi

Program berhasil melakukan simulasi proses compiler pada konstruksi percabangan **if-else**, mulai dari proses pembentukan token hingga menghasilkan Three Address Code (TAC).

---

# Pengembang

Nama : Apri

Mata Kuliah : Compiler

Semester : 6

Universitas : Pamulang

Tahun : 2026