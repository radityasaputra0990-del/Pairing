import os
import time
import random 

# --- ANSI Escape Codes untuk Warna dan Gaya ---
GREEN = '\033[92m'
BRIGHT_GREEN = '\033[1;92m'
WHITE = '\033[97m'
CYAN = '\033[96m'
RED = '\033[91m'
YELLOW = '\033[93m' 
RESET = '\033[0m'

def clear_screen():
    """Membersihkan layar terminal."""
    os.system('clear')

def type_print(text, delay=0.04):
    """Mencetak teks dengan efek ketikan/typing effect."""
    for char in text:
        # flush=True memastikan teks langsung muncul tanpa delay
        print(char, end='', flush=True) 
        time.sleep(delay)
    print() # Pindah ke baris baru setelah selesai

def open_url(url):
    """Membuka URL menggunakan perintah Termux (Jika dijalankan di Pydroid, ini hanya menampilkan pesan)."""
    open_command = f'termux-open-url "{url}"'
    
    if os.system(open_command) != 0:
        print(f"\n{RED}PERINGATAN:{RESET} Gagal membuka browser otomatis.")
        print(f"{CYAN}Silakan buka link ini secara manual di browser: {url}{RESET}")


def handle_choice(choice):
    """Menangani aksi berdasarkan pilihan pengguna."""
    clear_screen()
    
    try:
        choice = int(choice)
    except ValueError:
        print(f"\n{RED}Pilihan tidak valid. Harus berupa angka!{RESET}")
        time.sleep(2)
        return

    if choice == 1:
        print(f"{BRIGHT_GREEN}>> Anda memilih: 1. Autentikasi Pairing Code{RESET}")
        print("-" * 40)
        
        # --- LOGIKA INPUT NOMOR ---
        while True:
            nomor = input(f"Masukkan Nomor WhatsApp (misal: 62831xxxx): {WHITE}").strip()
            if nomor.startswith('62') and len(nomor) >= 8 and nomor.isdigit():
                break
            else:
                print(f"{RED}Nomor tidak valid. Harus diawali '62' dan terdiri dari angka.{RESET}")
        
        # --- LOGIKA INPUT BATAS PAIRING ---
        while True:
            batas_pairing = input(f"Pilih Batas Pairing (1-10): {WHITE}").strip()
            if batas_pairing.isdigit() and 1 <= int(batas_pairing) <= 10:
                break
            else:
                print(f"{RED}Batas pairing tidak valid. Masukkan angka antara 1 sampai 10.{RESET}")
        
        
        # --- LOGIKA LOADING ANIMASI KETIKAN & RANDOM SIMULASI ---
        
        batas_int = int(batas_pairing)
        send_success = True
        fail_attempt = 0
        
        # Daftar pesan error acak
        error_messages = [
            "Gagal Koneksi ke Server WA",
            "Sesi Otentikasi Kedaluwarsa",
            "Kesalahan Protokol (Code 502)",
            "Timeout Saat Menerima Code",
            "Nomor Tidak Dikenali/Diblokir",
            "Koneksi Terputus (Lost Connection)"
        ]
        
        print(f"\n{YELLOW}==============================================={RESET}")
        type_print(f"{GREEN}# Sedang Mengirim Pairing... (Percobaan {batas_int} kali){RESET}", delay=0.02)
        print(f"{YELLOW}==============================================={RESET}")

        # Looping simulasi
        for i in range(1, batas_int + 1):
            
            type_print(f"[{i}/{batas_int}] Mencoba mengirim pairing code...", delay=0.01)
            time.sleep(1) 

            # Cek Kegagalan Acak
            # Jika percobaan sudah mencapai 6 ATAU lebih, kita buat peluang gagal jadi 0% (dijamin sukses)
            if i >= 6:
                chance = 0 # 0% peluang gagal
            else:
                chance = 15 # 15% peluang gagal
            
            # Jika angka acak kurang dari atau sama dengan chance, maka dianggap gagal
            if random.randint(1, 100) <= chance: 
                send_success = False
                fail_attempt = i
                break
            
        # --- BAGIAN HASIL AKHIR ---
        print("\n" + "=" * 40)
        
        if send_success:
            # Teks Sukses
            type_print(f"{BRIGHT_GREEN}==== DONE PAIRING TERKIRIM SUKSES ===={RESET}", delay=0.03)
            type_print(f"{BRIGHT_GREEN}===== TERIMA KASIH UDAH MAKEK :) =====", delay=0.03)
            type_print(f"{BRIGHT_GREEN}====== THANKS FOR @andikz AND @ramz/ellz ;) ===={RESET}", delay=0.03)
            
            # Instruksi untuk menjalankan kode JS
            print(f"\n{WHITE}Sekarang, BUKA TERMINAL (Termux) dan jalankan perintah ini:{RESET}")
            print(f"{CYAN}node code.js {nomor} {batas_pairing}{RESET}")

        else:
            # Teks Error
            random_error = random.choice(error_messages)
            type_print(f"{RED}# Pairing Code Tidak Terkirim :( (Eror di percobaan ke-{fail_attempt}){RESET}", delay=0.03)
            type_print(f"{RED}Detail Eror: {random_error}{RESET}", delay=0.03)
            
            print(f"\n{RED}Silakan coba lagi. Eror terjadi pada percobaan ke-{fail_attempt} dari {batas_int}.{RESET}")
            time.sleep(2)
            
        print("\n" + "=" * 40)
        time.sleep(5)
        
    elif choice == 2:
        YOUTUBE_URL = "https://www.youtube.com/@AndikzVip"
        print(f"{BRIGHT_GREEN}>> Anda memilih: 2. Subscribe ch Admin{RESET}")
        print("-" * 30)
        print(f"\n{CYAN}Mencoba membuka channel YouTube: {YOUTUBE_URL}{RESET}")
        open_url(YOUTUBE_URL) 
        print(f"\n{BRIGHT_GREEN}Silakan berikan Subscribe dan kembali ke menu.{RESET}")
        time.sleep(5)
        
    elif choice == 3:
        TELEGRAM_URL = "https://t.me/AndikzCrash"
        print(f"{BRIGHT_GREEN}>> Anda memilih: 3. Chat Kontak (Andikz){RESET}")
        print("-" * 30)
        print(f"\n{CYAN}Mencoba membuka kontak Telegram: {TELEGRAM_URL}{RESET}")
        open_url(TELEGRAM_URL)
        print(f"\n{BRIGHT_GREEN}Anda akan diarahkan ke Telegram. Silakan kirim pesan Anda.{RESET}")
        time.sleep(5)
        
    elif choice == 99:
        print(f"\n{CYAN}Keluar dari program. Sampai jumpa!{RESET}")
        time.sleep(1)
        exit()
        
    else:
        print(f"\n{RED}Pilihan {choice} tidak terdaftar.{RESET}")
    
    input(f"\n{WHITE}Tekan ENTER untuk kembali ke menu...{RESET}")
    main_program()


def display_menu():
    """Menampilkan menu utama."""
    
    BRIGHT_GREEN = '\033[1;92m'
    GREEN = '\033[92m'
    WHITE = '\033[97m'
    CYAN = '\033[96m'
    RESET = '\033[0m'

    clear_screen()

    # ASCII ART
    print(f"{BRIGHT_GREEN}========================================================================================{RESET}")
    print(f"{GREEN}___________  ___  ___  ___      ______  ___  ___________ _____ _   _ _____ {RESET}")
    print(f"{GREEN}/  ___| ___ \\/ _ \\ |  \\/  |      | ___ \\/ _ \\|_   _| ___ \\_   _| \\ | |  __ \\{RESET}")
    print(f"{GREEN}\\ `--.| |_/ / /_\\ \\| .  . |______| |_/ / /_\\ \\ | | | |_/ / | | |  \\| | |  \\/{RESET}")
    print(f"{GREEN} `--. \\  __/|  _  || |\\/| |______|  __/|  _  | | | |    /  | | | . ` | | __ {RESET}")
    print(f"{GREEN}/\\__/ / |   | | | || |  | |      | |   | | | |_| |_| |\\ \\ _| |_| |\\  | |_\\ \\{RESET}")
    print(f"{GREEN}\\____/\\_|   \\_| |_/\\_|  |_/      \\_|   \\_| |_/\\___/\\_| \\_|\\___/\\_| \\_/\\____/{RESET}")
    print(f"{BRIGHT_GREEN}========================================================================================{RESET}")
    
    # Teks informasi
    print(f"\n{GREEN}KUOTA Murah v1.1 - Pairing Tools{RESET}")
    print(f"{WHITE}Author : Sumarr ID{RESET}")
    print(f"{WHITE}TikTok : Sumarr_ID{RESET}")
    print(f"{WHITE}Gitlab : https://gitlab.com/Sumarr-ID{RESET}")
    print(f"\n{CYAN}© 2025 Premium Version{RESET}")
    
    # Bagian Pilihan Operator
    print(f"\n{BRIGHT_GREEN}=== PILIH MENU ==={RESET}")
    
    operators = ["Autentikasi Pairing Code", "Subscribe ch Admin", "Chat Kontak (Andikz)"]
    for i, op in enumerate(operators, 1):
        print(f"{WHITE}[{i}]{RESET} {op}")
    print(f"{WHITE}[99]{RESET} Keluar (Exit)")
    print(f"\n{WHITE}Pilih menu (1-3 atau 99):{RESET} ", end="")
    try:
        return input().strip()
    except:
        return '99'


def main_program():
    """Fungsi utama untuk menjalankan loop menu."""
    while True:
        choice = display_menu()
        if choice.isdigit():
            handle_choice(choice)
        elif choice.lower() in ['q', 'exit', '99']:
            print(f"\n{CYAN}Keluar dari program. Sampai jumpa!{RESET}")
            time.sleep(1)
            break
        else:
            print(f"\n{RED}Pilihan '{choice}' tidak valid. Harus berupa angka.{RESET}")
            time.sleep(2)
            
if __name__ == "__main__":
    try:
        main_program()
    except Exception as e:
        print(f"Terjadi kesalahan fatal: {e}")
