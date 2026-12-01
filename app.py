import streamlit as st
import sympy as sp
import requests
import uuid
import re
import pandas as pd
import math
import html

# ============================================================
# KONFIGURASI HALAMAN
# ============================================================
st.set_page_config(
    page_title="MECH MATRIX | Engineering Calculator",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# DESAIN: PUTIH, BIRU, KUNING
# ============================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;600;700;800&family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --navy:#12345b; --blue:#1769aa; --blue2:#278bd0;
    --yellow:#f4c542; --ink:#18324f; --muted:#62758b;
    --paper:#f4f7fb; --white:#ffffff;
}
.stApp {
    background:
      radial-gradient(circle at 92% 4%, rgba(39,139,208,.13), transparent 24%),
      radial-gradient(circle at 4% 42%, rgba(244,197,66,.13), transparent 22%),
      linear-gradient(135deg,#f8fbff 0%,#edf3fa 55%,#ffffff 100%);
    color:var(--ink); font-family:'Inter',sans-serif;
}
[data-testid="stHeader"] { background:rgba(248,251,255,.88); }
[data-testid="stSidebar"] {
    background:linear-gradient(180deg,#12345b 0%,#0d2746 100%);
    border-right:4px solid var(--yellow);
}
[data-testid="stSidebar"] * { color:#fff !important; }
.block-container { padding-top:1.5rem; padding-bottom:3rem; max-width:1550px; }
h1,h2,h3,h4,p,label { color:var(--ink); }
.hero {
    position:relative; overflow:hidden; padding:30px 34px;
    border-radius:22px; margin-bottom:20px;
    background:linear-gradient(112deg,#12345b 0%,#1769aa 72%,#278bd0 100%);
    border:1px solid #0d4d85;
    box-shadow:0 14px 35px rgba(18,52,91,.18);
}
.hero:before {
    content:""; position:absolute; right:-45px; top:-100px;
    width:310px; height:310px; border:24px solid rgba(255,255,255,.10);
    border-radius:50%;
}
.hero:after {
    content:"⚙"; position:absolute; right:38px; top:-37px;
    font-size:190px; color:rgba(255,255,255,.13);
}
.hero-kicker { color:#ffe28a; font:700 11px 'Orbitron',sans-serif; letter-spacing:3px; }
.hero-title { color:#fff; font:800 clamp(25px,4vw,42px) 'Orbitron',sans-serif; margin:10px 0 7px; }
.hero-sub { color:#e1efff; font-size:14px; max-width:760px; }
.tag {
 display:inline-block; padding:5px 10px; border-radius:30px;
 border:1px solid rgba(255,226,138,.75); background:rgba(244,197,66,.17);
 color:#fff1b9; font-size:10px; font-weight:800; letter-spacing:1px;
}
.panel {
 background:#fff; border:1px solid #d9e4f0; border-left:5px solid var(--blue);
 border-radius:15px; padding:17px 19px; margin-bottom:14px;
 box-shadow:0 5px 17px rgba(26,67,109,.055);
}
.panel-title { font:700 12px 'Orbitron',sans-serif; color:var(--blue); letter-spacing:1px; }
.metric {
 background:linear-gradient(145deg,#fff,#edf5fd); border:1px solid #d5e3f1;
 border-bottom:4px solid var(--yellow); border-radius:14px;
 padding:15px 17px; min-height:88px; box-shadow:0 5px 15px rgba(25,70,115,.06);
}
.metric-label { color:#60758c; font-size:10px; text-transform:uppercase; letter-spacing:1.1px; }
.metric-value { color:#12345b; font:700 23px 'Orbitron',sans-serif; margin-top:7px; }
div.stButton > button {
 border-radius:10px; border:1px solid #145d9c;
 background:linear-gradient(100deg,#1769aa,#278bd0);
 color:#fff; font-weight:800; min-height:43px;
}
div.stButton > button:hover {
 border-color:#d9a900; color:#fff; background:linear-gradient(100deg,#14578f,#1769aa);
 box-shadow:0 0 0 3px rgba(244,197,66,.22);
}
.stTextArea textarea,.stTextInput input,.stNumberInput input {
 background:#fff !important; color:#18324f !important; border-radius:9px !important;
}
[data-testid="stDataFrame"],[data-testid="stDataEditor"] {
 border:1px solid #cfdeed; border-radius:10px; background:#fff;
}
[data-testid="stDataEditor"] {
 border:2px solid #f4c542 !important; border-radius:10px !important;
 background:#fff !important; overflow:auto;
}
[data-testid="stDataEditor"] [role="grid"] { background:#fff !important; }
[data-testid="stDataEditor"] [role="columnheader"] {
 background:#edf5fd !important; color:#12345b !important;
 border-bottom:2px solid #f4c542 !important;
}
[data-testid="stDataEditor"] input {
 background:#fff !important; color:#18324f !important;
}
[data-testid="stDataEditor"] [role="gridcell"] { background:#fff !important; }
/* Garis pemisah pada kolom konstanta b di editor SPL */
[data-testid="stDataEditor"] [role="columnheader"]:last-child,
[data-testid="stDataEditor"] [role="row"] > [role="gridcell"]:last-child {
 border-left:3px solid #1769aa !important;
}
div[data-baseweb="select"] > div { background:#fff; }
hr { border-color:#d9e4f0; }
.small-note { color:#647990; font-size:12px; }
div[data-testid="stAlert"] { border-radius:10px; }
.result-card {
 background:#fff; border:1px solid #d9e4f0; border-top:4px solid #f4c542;
 border-radius:14px; padding:16px; box-shadow:0 5px 16px rgba(26,67,109,.05);
}
.step-item {
 background:#f4f8fd; border:1px solid #dce7f2; border-left:4px solid #278bd0;
 border-radius:9px; padding:10px 12px; margin:7px 0; color:#18324f;
}
.footer { text-align:center; color:#73869a; font-size:11px; letter-spacing:1px; }
</style>
""", unsafe_allow_html=True)

# ============================================================
# FUNGSI SUPABASE
# ============================================================
def hitung_penggunaan():
    try:
        url = st.secrets.get("SUPABASE_URL", "").strip().rstrip("/")
        key = st.secrets.get("SUPABASE_ANON_KEY", "").strip()
        if not url or not key:
            return None, "Koneksi Supabase belum diatur"
        if "visit_id" not in st.session_state:
            st.session_state.visit_id = uuid.uuid4().hex
        response = requests.post(
            url + "/rest/v1/rpc/register_visit",
            headers={"apikey": key, "Authorization": "Bearer " + key,
                     "Content-Type": "application/json"},
            json={"p_session_id": st.session_state.visit_id}, timeout=8
        )
        response.raise_for_status()
        return int(response.json()), None
    except Exception as e:
        return None, str(e)

# ============================================================
# PEMBACA MATRIKS
# ============================================================
def parse_matriks(teks, baris, kolom):
    hasil = []
    for nomor, line in enumerate(teks.splitlines(), start=1):
        line = line.strip()
        if not line:
            continue
        bagian = [x for x in re.split(r"[,;\s]+", line) if x]
        if len(bagian) != kolom:
            raise ValueError(f"Baris {nomor} berisi {len(bagian)} elemen, seharusnya {kolom}.")
        row = []
        for item in bagian:
            try:
                row.append(sp.sympify(item, rational=True))
            except Exception:
                raise ValueError(f"Elemen '{item}' tidak dapat dibaca. Gunakan angka atau pecahan seperti 1/2.")
        hasil.append(row)
    if len(hasil) != baris:
        raise ValueError(f"Jumlah baris yang dimasukkan {len(hasil)}, seharusnya {baris}.")
    return sp.Matrix(hasil)

def gauss_jordan(matrix, max_catatan=120):
    """
    Mengembalikan matriks RREF, daftar langkah terperinci, dan total operasi.
    Setiap langkah menyimpan operasi, nilai pivot/faktor, dan matriks setelah operasi.
    Snapshot dibatasi agar matriks besar tidak menghabiskan memori.
    """
    M = sp.Matrix(matrix)
    rows, cols = M.shape
    pivot_col = 0
    catatan = []
    total = 0

    def simpan(operasi, detail):
        nonlocal total
        total += 1
        if len(catatan) < max_catatan:
            catatan.append({
                "operasi": operasi,
                "detail": detail,
                "matriks": M.copy()
            })

    for r in range(rows):
        if pivot_col >= cols:
            break

        pivot_row = next((i for i in range(r, rows) if M[i, pivot_col] != 0), None)
        while pivot_row is None:
            pivot_col += 1
            if pivot_col >= cols:
                return M.applyfunc(sp.simplify), catatan, total
            pivot_row = next((i for i in range(r, rows) if M[i, pivot_col] != 0), None)

        if pivot_row != r:
            M.row_swap(r, pivot_row)
            simpan(
                f"R{r+1} ↔ R{pivot_row+1}",
                f"Tukar baris R{r+1} dengan R{pivot_row+1}. Baris dipindahkan tanpa mengubah nilai elemennya."
            )

        nilai_pivot = sp.simplify(M[r, pivot_col])
        if nilai_pivot != 1:
            M.row_op(r, lambda v, j: sp.simplify(v / nilai_pivot))
            simpan(
                f"R{r+1} → R{r+1} ÷ ({sp.sstr(nilai_pivot)})",
                f"Nilai pivot = {sp.sstr(nilai_pivot)}. Setiap elemen pada baris R{r+1} dibagi {sp.sstr(nilai_pivot)} agar pivot menjadi 1."
            )

        for i in range(rows):
            if i != r and M[i, pivot_col] != 0:
                faktor = sp.simplify(M[i, pivot_col])
                M.row_op(i, lambda v, j: sp.simplify(v - faktor * M[r, j]))
                simpan(
                    f"R{i+1} → R{i+1} − ({sp.sstr(faktor)})R{r+1}",
                    f"Nilai pengali = {sp.sstr(faktor)}. Setiap elemen R{i+1} dikurangi hasil perkalian {sp.sstr(faktor)} dengan elemen seposisi pada R{r+1}."
                )
        pivot_col += 1

    return M.applyfunc(sp.simplify), catatan, total



def tampilkan_matriks(matriks, jumlah_variabel=None):
    """
    Menampilkan matriks dengan label x1, x2, ... untuk SPL.
    Garis vertikal tebal memisahkan koefisien variabel dan kolom konstanta.
    """
    if jumlah_variabel is None:
        st.dataframe(
            pd.DataFrame(matriks.tolist()),
            width="content",
            hide_index=True
        )
        return

    headers = [f"x<sub>{j+1}</sub>" for j in range(jumlah_variabel)] + ["b"]
    bagian = [
        "<div style='overflow-x:auto; margin:8px 0 14px 0;'>",
        "<table style='border-collapse:collapse; background:#fff; color:#18324f; "
        "font-family:Inter,Arial,sans-serif; font-size:14px; width:auto; "
        "border:1px solid #9bb2c9;'>",
        "<thead><tr>"
    ]
    for j, header in enumerate(headers):
        separator = "border-left:3px solid #1769aa;" if j == jumlah_variabel else ""
        bagian.append(
            f"<th style='padding:8px 15px; text-align:center; background:#edf5fd; "
            f"border:1px solid #c7d7e7; border-bottom:2px solid #f4c542; "
            f"{separator}'>{header}</th>"
        )
    bagian.append("</tr></thead><tbody>")

    for i in range(matriks.rows):
        bagian.append("<tr>")
        for j in range(matriks.cols):
            nilai = html.escape(sp.sstr(matriks[i, j]))
            separator = "border-left:3px solid #1769aa;" if j == jumlah_variabel else ""
            bagian.append(
                f"<td style='padding:8px 15px; text-align:center; "
                f"border:1px solid #d5e1ec; {separator}'>{nilai}</td>"
            )
        bagian.append("</tr>")
    bagian.append("</tbody></table></div>")
    st.markdown("".join(bagian), unsafe_allow_html=True)


def tampilkan_langkah_kolom(catatan, total, jumlah_variabel=None):
    with st.container(border=True):
        st.markdown("#### 🧭 Langkah-Langkah Pengerjaan")
        if not catatan:
            st.info("Matriks tidak memerlukan operasi baris elementer.")
            return
        st.caption(f"Total operasi: {total} • Matriks setelah setiap operasi ditampilkan di bawah.")
        for i, langkah in enumerate(catatan, start=1):
            with st.expander(f"Langkah {i}: {langkah['operasi']}", expanded=(i == 1)):
                st.markdown(f"**Operasi baris:** `{langkah['operasi']}`")
                st.write(langkah["detail"])
                st.markdown("**Matriks setelah operasi:**")
                matriks_langkah = langkah["matriks"]
                if matriks_langkah.rows * matriks_langkah.cols <= 2500:
                    tampilkan_matriks(matriks_langkah, jumlah_variabel)
                else:
                    st.caption(
                        f"Ukuran matriks {matriks_langkah.rows} × {matriks_langkah.cols}. "
                        "Tampilan penuh disembunyikan untuk menjaga kinerja halaman."
                    )
                    st.write(
                        f"Elemen bukan nol: {sum(1 for v in matriks_langkah if v != 0):,}"
                    )
        if total > len(catatan):
            st.warning(
                f"Rincian menyimpan {len(catatan)} langkah pertama dari {total} operasi "
                "agar penggunaan memori tetap terkendali."
            )


def tampilkan_hasil(judul, matriks, jumlah_variabel=None):
    with st.container(border=True):
        st.markdown(f"#### 📊 {judul}")
        tampilkan_matriks(matriks, jumlah_variabel)

# ============================================================
# SIDEBAR DAN HEADER
# ============================================================
with st.sidebar:
    st.markdown("<div style='font:800 20px Orbitron;color:#ffe28a'>⚙ MECH MATRIX</div>", unsafe_allow_html=True)
    st.caption("MECHANICAL ENGINEERING TOOLKIT")
    st.markdown("---")
    menu = st.radio(
        "PILIH MODUL PERHITUNGAN",
        ["Beranda", "RREF Matrix", "Inverse Matrix", "Sistem Persamaan Linear"],
        index=0
    )
    st.markdown("---")
    st.markdown("**ENGINEERING MODULES**")
    st.caption("Linear Algebra • Gauss-Jordan • Matrix Solver")
    st.markdown("---")
    st.caption("MECH MATRIX • Version 3.3")

jumlah_pengguna, error_supabase = hitung_penggunaan()

st.markdown("""
<div class="hero">
 <div class="hero-kicker">MECHANICAL ENGINEERING • MATRIX LAB</div>
 <div class="hero-title">MECH MATRIX</div>
 <div class="hero-sub">Ruang kerja perhitungan matriks untuk mahasiswa teknik. Susun matriks, lakukan reduksi, dan pelajari setiap tahapan penyelesaian.</div>
 <div style="margin-top:17px"><span class="tag">RREF</span> &nbsp; <span class="tag">INVERSE</span> &nbsp; <span class="tag">LINEAR SYSTEM</span> &nbsp; <span class="tag">GAUSS-JORDAN</span></div>
</div>
""", unsafe_allow_html=True)

m1, m2, m3 = st.columns(3)
with m1:
    st.markdown("<div class='metric'><div class='metric-label'>Calculation Engine</div><div class='metric-value'>SYMPY</div></div>", unsafe_allow_html=True)
with m2:
    st.markdown("<div class='metric'><div class='metric-label'>Maximum Dimension</div><div class='metric-value'>1000 × 1000</div></div>", unsafe_allow_html=True)
with m3:
    nilai = f"{jumlah_pengguna:,}" if jumlah_pengguna is not None else "—"
    st.markdown(f"<div class='metric'><div class='metric-label'>Recorded Sessions</div><div class='metric-value'>{nilai}</div></div>", unsafe_allow_html=True)

if error_supabase:
    st.caption("Penghitung sesi belum terhubung. Kalkulator tetap dapat digunakan.")

# ============================================================
# BERANDA
# ============================================================
if menu == "Beranda":
    st.markdown("## 🏗️ Engineering Workspace")
    st.write("Pilih modul perhitungan pada menu di sebelah kiri untuk mulai bekerja.")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("<div class='panel'><div class='panel-title'>01 / RREF MATRIX</div><h3>▦ Reduksi Matriks</h3><p class='small-note'>Mengubah matriks menjadi Reduced Row Echelon Form menggunakan operasi baris elementer.</p></div>", unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='panel'><div class='panel-title'>02 / INVERSE MATRIX</div><h3>◈ Invers Matriks</h3><p class='small-note'>Menghitung invers matriks persegi dengan metode Gauss-Jordan.</p></div>", unsafe_allow_html=True)
    with c3:
        st.markdown("<div class='panel'><div class='panel-title'>03 / LINEAR SYSTEM</div><h3>∑ Sistem Persamaan</h3><p class='small-note'>Menyelesaikan SPL dan mengidentifikasi jenis solusinya.</p></div>", unsafe_allow_html=True)
    st.markdown("### ⚙️ Panduan penggunaan")
    st.markdown("""
    1. Pilih modul perhitungan.
    2. Tentukan jumlah baris dan kolom.
    3. Isi tabel yang secara otomatis dimulai dari angka **0**.
    4. Untuk matriks besar, pindah halaman baris/kolom pada tabel.
    5. Klik **HITUNG SEKARANG** untuk melihat langkah pengerjaan dan hasil.
    """)
    st.info("Tabel menggunakan halaman berukuran 20 × 20 agar matriks hingga 1000 × 1000 tetap dapat diisi tanpa menampilkan satu juta sel sekaligus. Perhitungan matriks yang sangat besar tetap dapat memerlukan waktu dan memori tinggi.")

# ============================================================
# MODUL INPUT DAN PERHITUNGAN
# ============================================================
else:
    ikon = "▦" if menu == "RREF Matrix" else "◈" if menu == "Inverse Matrix" else "∑"
    st.markdown(f"## {ikon} {menu}")
    st.markdown("<div class='panel-title'>MATRIX CONFIGURATION</div>", unsafe_allow_html=True)

    if menu == "Inverse Matrix":
        ukuran = int(st.number_input("Ukuran matriks persegi", min_value=1, max_value=1000, value=2, step=1))
        baris = kolom = ukuran
    elif menu == "Sistem Persamaan Linear":
        c1, c2 = st.columns(2)
        with c1:
            baris = int(st.number_input("Jumlah persamaan (baris)", min_value=1, max_value=1000, value=2, step=1))
        with c2:
            variabel = int(st.number_input("Jumlah variabel", min_value=1, max_value=999, value=2, step=1))
        kolom = variabel + 1
        st.caption(f"Matriks augmented: {baris} × {kolom}. Kolom x₁ sampai x{variabel} berisi koefisien variabel, sedangkan kolom b berisi nilai konstanta.")
    else:
        c1, c2 = st.columns(2)
        with c1:
            baris = int(st.number_input("Jumlah baris", min_value=1, max_value=1000, value=3, step=1))
        with c2:
            kolom = int(st.number_input("Jumlah kolom", min_value=1, max_value=1000, value=3, step=1))

    st.markdown(
        f"<div class='small-note'>DIMENSI INPUT: <b>{baris} BARIS × {kolom} KOLOM</b> &nbsp; • &nbsp; MAKSIMUM 1.000</div>",
        unsafe_allow_html=True
    )
    st.markdown("---")
    st.markdown("### ⌨️ Masukkan Elemen Matriks")
    st.write("Tabel input berwarna putih dengan bingkai kuning. Lebar tabel mengikuti jumlah kolom yang sedang ditampilkan. Semua sel dimulai dari angka 0.")
    if menu == "Sistem Persamaan Linear":
        st.info("Untuk SPL, masukkan koefisien variabel terlebih dahulu dan letakkan konstanta pada kolom paling akhir.")

    # Editor berhalaman: hanya 20 x 20 sel yang ditampilkan pada satu waktu.
    # Nilai yang diubah disimpan secara sparse agar tidak membuat 1 juta sel di memori.
    PAGE = 20
    module_key = menu.lower().replace(" ", "_")
    store_key = "sparse_" + module_key
    if store_key not in st.session_state:
        st.session_state[store_key] = {}
    if "dimension_" + module_key not in st.session_state:
        st.session_state["dimension_" + module_key] = (baris, kolom)
    if st.session_state["dimension_" + module_key] != (baris, kolom):
        st.session_state[store_key] = {}
        st.session_state["dimension_" + module_key] = (baris, kolom)
        st.session_state["page_r_" + module_key] = 0
        st.session_state["page_c_" + module_key] = 0

    total_page_r = math.ceil(baris / PAGE)
    total_page_c = math.ceil(kolom / PAGE)
    pr_key = "page_r_" + module_key
    pc_key = "page_c_" + module_key
    st.session_state.setdefault(pr_key, 0)
    st.session_state.setdefault(pc_key, 0)

    # Tombol panah atas/bawah untuk berpindah halaman baris.
    # Di dalam editor, tombol panah keyboard ↑/↓ juga memindahkan fokus antar-sel.
    nav_up, nav_down, nav_info = st.columns([1, 1, 2])
    with nav_up:
        if st.button("↑ Baris sebelumnya", key="up_" + module_key,
                      disabled=(st.session_state.get(pr_key, 0) <= 0),
                      use_container_width=True):
            st.session_state[pr_key] = max(0, st.session_state.get(pr_key, 0) - 1)
    with nav_down:
        if st.button("↓ Baris berikutnya", key="down_" + module_key,
                      disabled=(st.session_state.get(pr_key, 0) >= total_page_r - 1),
                      use_container_width=True):
            st.session_state[pr_key] = min(total_page_r - 1, st.session_state.get(pr_key, 0) + 1)
    with nav_info:
        st.caption("Gunakan ↑/↓ untuk berpindah halaman baris. Saat mengedit sel, tombol panah keyboard ↑/↓ memindahkan pilihan sel.")

    p1, p2 = st.columns(2)
    with p1:
        page_r = st.selectbox(
            "Halaman baris",
            options=list(range(total_page_r)),
            format_func=lambda x: f"Baris {x*PAGE+1}–{min((x+1)*PAGE, baris)}",
            key=pr_key
        )
    with p2:
        page_c = st.selectbox(
            "Halaman kolom",
            options=list(range(total_page_c)),
            format_func=lambda x: f"Kolom {x*PAGE+1}–{min((x+1)*PAGE, kolom)}",
            key=pc_key
        )

    r_start, c_start = page_r * PAGE, page_c * PAGE
    r_end, c_end = min(r_start + PAGE, baris), min(c_start + PAGE, kolom)
    st.caption(f"Menampilkan sel baris {r_start+1}–{r_end} dan kolom {c_start+1}–{c_end}. Gunakan pilihan halaman untuk berpindah bagian tabel.")

    data = []
    sparse = st.session_state[store_key]
    for r in range(r_start, r_end):
        row = [sparse.get((r, c), 0) for c in range(c_start, c_end)]
        data.append(row)
    if menu == "Sistem Persamaan Linear":
        col_names = [
            (f"x{c+1}" if c < variabel else "┃ b")
            for c in range(c_start, c_end)
        ]
    else:
        col_names = [f"C{c+1}" for c in range(c_start, c_end)]
    df = pd.DataFrame(data, columns=col_names)

    editor_key = f"editor_{module_key}_{page_r}_{page_c}_{baris}_{kolom}"
    edited_df = st.data_editor(
        df,
        key=editor_key,
        width="content",
        hide_index=False,
        num_rows="fixed",
        height=min(620, 90 + (r_end-r_start)*32),
        column_config={
            name: st.column_config.NumberColumn(name, step=1, format="%g")
            for name in col_names
        }
    )

    # Simpan hanya nilai nonnol; sel yang dikosongkan kembali dianggap nol.
    for local_r in range(r_end-r_start):
        for local_c in range(c_end-c_start):
            global_r, global_c = r_start + local_r, c_start + local_c
            value = edited_df.iloc[local_r, local_c]
            if pd.isna(value) or value == 0:
                sparse.pop((global_r, global_c), None)
            else:
                sparse[(global_r, global_c)] = value
    st.session_state[store_key] = sparse

    with st.expander("Petunjuk pengisian tabel"):
        st.write("- Setiap sel yang belum diubah bernilai 0.")
        st.write("- Tabel ditampilkan per halaman 20 × 20. Pilih halaman baris dan kolom untuk menuju bagian lainnya.")
        st.write("- Nilai yang sudah diisi akan tetap tersimpan saat berpindah halaman.")
        st.write("- Untuk SPL, kolom terakhir merupakan nilai konstanta b dan diberi garis pembatas.")
        st.write("- Gunakan tombol ↑ dan ↓ untuk berpindah halaman baris; tombol panah keyboard juga dapat digunakan untuk berpindah antar-sel di editor.")

    tombol = st.button("⚡ HITUNG SEKARANG", use_container_width=True)

    if tombol:
        try:
            if baris * kolom > 10000:
                st.warning("Ukuran matriks sangat besar. Proses dapat memerlukan waktu dan memori yang tinggi.")
            with st.spinner("Sedang menghitung matriks..."):
                # Bentuk matriks lengkap dari nilai yang disimpan; sel lain otomatis nol.
                A = sp.zeros(baris, kolom)
                for (r, c), value in st.session_state[store_key].items():
                    A[r, c] = sp.sympify(str(value), rational=True)

                st.markdown("---")
                st.markdown("### 📥 Matriks Input")
                if baris * kolom <= 2500:
                    if menu == "Sistem Persamaan Linear":
                        tampilkan_hasil("Matriks Input", A, jumlah_variabel=variabel)
                    else:
                        tampilkan_hasil("Matriks Input", A)
                else:
                    st.caption(f"Matriks input berukuran {baris} × {kolom}; ditampilkan ringkas agar halaman tidak terlalu berat.")
                    st.write(f"Jumlah elemen: {baris*kolom:,} • Elemen bukan nol: {len(st.session_state[store_key]):,}")

                if menu == "RREF Matrix":
                    hasil, langkah, total = gauss_jordan(A)
                    st.markdown("### 📌 Hasil Perhitungan")
                    col_langkah, col_hasil = st.columns([1, 1], gap="large")
                    with col_langkah:
                        tampilkan_langkah_kolom(langkah, total)
                    with col_hasil:
                        tampilkan_hasil("Hasil RREF", hasil)

                elif menu == "Inverse Matrix":
                    if A.det() == 0:
                        st.error("Matriks tidak memiliki invers karena determinannya sama dengan nol.")
                    else:
                        augmented = A.row_join(sp.eye(A.rows))
                        hasil_aug, langkah, total = gauss_jordan(augmented)
                        invers = hasil_aug[:, A.cols:]
                        st.markdown("### 📌 Hasil Perhitungan")
                        col_langkah, col_hasil = st.columns([1, 1], gap="large")
                        with col_langkah:
                            tampilkan_langkah_kolom(langkah, total)
                        with col_hasil:
                            tampilkan_hasil("Hasil Invers Matriks", invers)

                elif menu == "Sistem Persamaan Linear":
                    augmented_rref, langkah, total = gauss_jordan(A)
                    tidak_konsisten = any(
                        all(augmented_rref[i, j] == 0 for j in range(variabel))
                        and augmented_rref[i, variabel] != 0
                        for i in range(augmented_rref.rows)
                    )
                    pivot_map = {}
                    for i in range(augmented_rref.rows):
                        for j in range(variabel):
                            if augmented_rref[i, j] != 0:
                                if augmented_rref[i, j] == 1 and all(
                                    augmented_rref[k, j] == 0
                                    for k in range(augmented_rref.rows) if k != i
                                ):
                                    pivot_map[j] = i
                                break

                    with st.container(border=True):
                        st.markdown("#### 🧮 Hasil Sistem Persamaan Linear")
                        if tidak_konsisten:
                            st.error("SPL tidak memiliki solusi (sistem tidak konsisten).")
                        else:
                            bebas = [j for j in range(variabel) if j not in pivot_map]
                            if len(pivot_map) == variabel:
                                st.success("SPL memiliki solusi tunggal.")
                            else:
                                st.success("SPL memiliki tak hingga banyak solusi.")
                            if bebas:
                                st.write("Variabel bebas:", ", ".join(f"x{j+1}" for j in bebas))
                            for j, i in sorted(pivot_map.items()):
                                ekspresi = augmented_rref[i, variabel] - sum(
                                    augmented_rref[i, k] * sp.Symbol(f"x_{k+1}") for k in bebas
                                )
                                st.latex(sp.Eq(sp.Symbol(f"x_{j+1}"), sp.simplify(ekspresi)))
                            if not pivot_map:
                                st.write("Semua variabel merupakan variabel bebas.")

                    st.markdown("### 📌 Rincian Perhitungan")
                    col_langkah, col_hasil = st.columns([1, 1], gap="large")
                    with col_langkah:
                        tampilkan_langkah_kolom(langkah, total, jumlah_variabel=variabel)
                    with col_hasil:
                        tampilkan_hasil("Hasil RREF Matriks Augmented (x₁ sampai xₙ | b)", augmented_rref, jumlah_variabel=variabel)

        except Exception as e:
            st.error(f"Input atau perhitungan belum berhasil: {e}")
            st.info("Periksa kembali ukuran matriks dan nilai yang dimasukkan.")

st.markdown("---")
st.markdown(
    "<div class='footer'>⚙ MECH MATRIX • MECHANICAL ENGINEERING MATRIX CALCULATOR<br>"
    "WHITE • BLUE • YELLOW | Built for learning, analysis, and engineering computation</div>",
    unsafe_allow_html=True
)
