# RAFFA AI ONLINE — Python

Aplikasi chat bergaya ChatGPT menggunakan Python, Streamlit, dan OpenAI API.

## Menjalankan
1. Gunakan Python 3.10+.
2. Di terminal pada folder ini jalankan:
   `pip install -r requirements.txt`
3. Jalankan:
   `streamlit run app.py`
4. Masukkan OpenAI API key di sidebar dan gunakan nama model yang tersedia di akun API.

Opsional: atur environment variable `OPENAI_API_KEY` dan `OPENAI_MODEL`.

Catatan:
- Koneksi internet dan API key diperlukan untuk menghasilkan jawaban AI.
- API dapat memiliki biaya dan batas penggunaan; bukan tanpa batas.
- Jangan membagikan API key atau menyimpan key di kode publik.
- Untuk online publik, deploy ke hosting Python/Streamlit dan simpan API key sebagai secret.
