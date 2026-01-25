import random
from typing import List, Dict

class TokenGame:
    def __init__(self):
        # Database tokoh dengan petunjuk yang progresif
        self.tokoh_list = [
            {
                "nama": "Soekarno",
                "petunjuk": [
                    "Tokoh berpengaruh dalam sejarah Indonesia",
                    "Presiden Indonesia pada era awal kemerdekaan",
                    "Dikenal dengan konsep Nasionalis-Agama-Komunis (Nasakom)",
                    "Pendiri bersama organisasi yang berjuang sejak 1927",
                    "Memiliki nama panjang: Soekarno Achmad Sukarnapoetra",
                    "Dikenal dengan semboyan 'Merdeka atau Mati'",
                ]
            },
            {
                "nama": "Muhammad Hatta",
                "petunjuk": [
                    "Tokoh penting dalam proklamasi kemerdekaan Indonesia",
                    "Wakil Presiden Indonesia yang pertama",
                    "Bersama Soekarno membaca teks proklamasi",
                    "Dikenal sebagai 'Bapak Koperasi Indonesia'",
                    "Ahli ekonomi yang merumuskan sistem ekonomi kerakyatan",
                    "Gelar 'Bung Hatta' diberikan dengan hormat oleh rakyat",
                ]
            },
            {
                "nama": "Raden Adjeng Kartini",
                "petunjuk": [
                    "Pejuang perempuan Indonesia",
                    "Hari Kartini dirayakan setiap 21 April",
                    "Tokoh penting dalam gerakan emansipasi wanita",
                    "Berasal dari keluarga bangsawan Jepara",
                    "Terkenal melalui kumpulan suratnya 'Habis Gelap Terbitlah Terang'",
                    "Pernah mengajar di sekolah untuk anak-anak perempuan yang kurang mampu",
                ]
            },
            {
                "nama": "Ki Hadjar Dewantara",
                "petunjuk": [
                    "Tokoh pendidikan Indonesia",
                    "Hari Pendidikan Nasional diperingati pada tanggal kelahirannya",
                    "Mendirikan sistem pendidikan yang terkenal di Yogyakarta",
                    "Memiliki sembotan 'Ing Ngarso Sung Tulodo' (memberi contoh dari depan)",
                    "Pendiri Taman Siswa tahun 1922",
                    "Nama aslinya Soewardi Soerjaningrat",
                ]
            },
            {
                "nama": "Bung Tomo",
                "petunjuk": [
                    "Pahlawan revolusi Indonesia dari Jawa Timur",
                    "Tokoh penting dalam Pertempuran Surabaya",
                    "Dikenal dengan pidato berapi-api di radio",
                    "Kampanye '10 Nopember' diperingati untuk menghormatinya",
                    "Nama lengkapnya Sutomo",
                    "Memimpin pertempuran di kota Surabaya melawan tentara Belanda",
                ]
            },
            {
                "nama": "Diponegoro",
                "petunjuk": [
                    "Pangeran yang memimpin perang melawan penjajah",
                    "Perang berlangsung selama 5 tahun di pulau Jawa",
                    "Tokoh dari era kesultanan Yogyakarta",
                    "Dikenal dengan gerilya di daerah pegunungan",
                    "Tertangkap dan diasingkan ke Makassar",
                    "Perang yang dipimpinnya disebut 'Perang Diponegoro' (1825-1830)",
                ]
            },
            {
                "nama": "Ahmad Yani",
                "petunjuk": [
                    "Jenderal militer Indonesia",
                    "Tokoh tragis dalam peristiwa Gerakan 30 September",
                    "Salah satu tokoh G30S/PKI yang terkenal",
                    "Kepribadian yang kuat dan teguh pendirian",
                    "Dimakamkan di Taman Makam Pahlawan Kalibata",
                    "Nama lengkapnya Jenderal Ahmad Yani, dikenal sebagai Jenderal paling dihormati",
                ]
            },
            {
                "nama": "Sukarno",
                "petunjuk": [
                    "Presiden pertama Indonesia",
                    "Tokoh utama kemerdekaan dan pemimpin pada era Orde Lama",
                    "Memiliki filosofi pembangunan bernama 'Bung Karno'",
                    "Pembawa semangat nasionalisme anti-penjajah",
                    "Dikenal dengan orasi yang kuat dan memukau",
                    "Wafat tahun 1970 setelah periode kepemimpinan yang panjang",
                ]
            }
        ]
        self.tokoh_sekarang = None
        self.petunjuk_terakhir = 0
        self.tebakan_salah = 0
    
    def mulai_game(self):
        """Memulai game baru"""
        self.tokoh_sekarang = random.choice(self.tokoh_list)
        self.petunjuk_terakhir = 0
        self.tebakan_salah = 0
        print("\n" + "="*50)
        print("GAME MENEBAK TOKOH INDONESIA")
        print("="*50)
        print("\nKamu harus menebak tokoh terkenal Indonesia!")
        print("Petunjuk akan semakin spesifik jika jawabanmu salah.\n")
        self.tampilkan_petunjuk()
    
    def tampilkan_petunjuk(self):
        """Tampilkan petunjuk berdasarkan jumlah tebakan salah"""
        if self.petunjuk_terakhir < len(self.tokoh_sekarang["petunjuk"]):
            petunjuk = self.tokoh_sekarang["petunjuk"][self.petunjuk_terakhir]
            print(f"\n🔍 Petunjuk #{self.petunjuk_terakhir + 1}: {petunjuk}")
            self.petunjuk_terakhir += 1
        else:
            print(f"\n✨ Tidak ada petunjuk baru lagi! Semua {len(self.tokoh_sekarang['petunjuk'])} petunjuk sudah diberikan.")
    
    def cek_jawaban(self, jawaban: str) -> bool:
        """Cek apakah jawaban benar"""
        jawaban_clean = jawaban.strip().lower()
        nama_clean = self.tokoh_sekarang["nama"].lower()
        
        # Cek kecocokan (exact match atau partial match)
        return jawaban_clean == nama_clean or jawaban_clean in nama_clean or nama_clean in jawaban_clean
    
    def bermain(self):
        """Loop game utama"""
        self.mulai_game()
        
        while True:
            try:
                jawaban = input("\n👤 Siapa tokoh ini? (atau ketik 'berhenti' untuk keluar): ").strip()
                
                if jawaban.lower() == 'berhenti':
                    print(f"\n❌ Game berakhir! Tokoh yang benar adalah: {self.tokoh_sekarang['nama']}")
                    break
                
                if not jawaban:
                    print("⚠️  Masukkan nama tokoh yang valid!")
                    continue
                
                if self.cek_jawaban(jawaban):
                    print(f"\n✅ BENAR! Tokoh ini adalah {self.tokoh_sekarang['nama']}!")
                    print(f"📊 Kamu membutuhkan {self.tebakan_salah} tebakan salah.")
                    
                    # Tanya main lagi
                    while True:
                        lagi = input("\nMainkan lagi? (ya/tidak): ").strip().lower()
                        if lagi in ['ya', 'y']:
                            self.bermain()
                            return
                        elif lagi in ['tidak', 'n']:
                            print("\n👋 Terima kasih sudah bermain! Sampai jumpa!")
                            return
                        else:
                            print("⚠️  Ketik 'ya' atau 'tidak'!")
                else:
                    self.tebakan_salah += 1
                    print(f"\n❌ Jawaban salah! Tebakan salah: {self.tebakan_salah}")
                    self.tampilkan_petunjuk()
            
            except KeyboardInterrupt:
                print("\n\n👋 Game dihentikan. Sampai jumpa!")
                break
            except Exception as e:
                print(f"⚠️  Terjadi kesalahan: {e}")


def main():
    """Fungsi main"""
    game = TokenGame()
    game.bermain()


if __name__ == "__main__":
    main()
