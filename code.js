// code.js

// --- DEPENDENSI NODE.JS ---
const fetch = require('node-fetch'); 
const pino = require('pino'); 
const { 
    useMultiFileAuthState, 
    makeWASocket 
} = require('@whiskeysockets/baileys'); 
// Pastikan Anda sudah menjalankan: npm install node-fetch pino @whiskeysockets/baileys


// --- 1. AMBIL ARGUMEN DARI PYTHON ---
const phoneNumber = process.argv[2]; // Nomor WA (dari pairing.py)
const pairingLimit = process.argv[3]; // Batas Pairing (dari pairing.py)

if (!phoneNumber || !pairingLimit) {
    console.error("==============================================");
    console.error("\x1b[31m[JS ERROR KRITIS]\x1b[0m Data (Nomor/Batas) tidak lengkap.");
    console.log("Pastikan skrip Python mengirim Nomor dan Batas Pairing.");
    console.error("==============================================");
    process.exit(1);
}

// --- 2. FUNGSI BOT BAILEYS ---
async function startBot() {
    console.log(`\n[JS INFO] Nomor Target: ${phoneNumber}`);
    console.log(`[JS INFO] Batas Pairing: ${pairingLimit}`);

    // Inisialisasi Auth State (folder 'Auth' akan dibuat)
    const { state, saveCreds } = await useMultiFileAuthState('Auth');
    
    try {
        const sock = makeWASocket({
            // Versi diambil menggunakan fetch (yang sudah kita definisikan)
            version: (await (await fetch('https://raw.githubusercontent.com/WhiskeySockets/Baileys/master/src/Defaults/baileys-version.json')).json()).version,
            browser: ["Ios", "Safari", "15.0"], 
            generateHighQualityLinkPreview: true,
            defaultQueryTimeoutMs: undefined, 
            printQRInTerminal: false, // Wajib false untuk Pairing Code
            auth: state,        
            logger: pino({ level: "error" }) // Hanya tampilkan error dari Baileys
        });
        
        // Simpan credential setiap ada update
        sock.ev.on('creds.update', saveCreds);

        if (!sock.authState.creds.registered) {
            console.log(`\n[JS INFO] Mencoba meminta Pairing Code untuk nomor ${phoneNumber}...`);

            let waNumber = phoneNumber.replace(/[^0-9]/g, ""); 

            // --- FUNGSI KRITIS: MEMINTA PAIRING CODE ---
            const code = await sock.requestPairingCode(waNumber, "xwabotzz");
            
            const pair = code.slice(0, 4) + "-" + code.slice(4, 8);
            
            // OUTPUT Pairing Code (Hasil Nyata)
            console.log(`\n==============================================`);
            console.log(`\x1b[35m[Pairing Code]\x1b[0m : \x1b[1m${pair}\x1b[0m`);
            console.log(`\x1b[32m[PENTING]\x1b[0m : Segera masukkan kode ini ke HP target.`);
            console.log(`==============================================\n`);
        
        } else {
            console.log(`\n[JS INFO] Akun sudah terdaftar di sesi ini (folder Auth sudah ada).`);
            console.log(`[JS INFO] Untuk pairing ulang, hapus folder 'Auth' terlebih dahulu.`);
        } 
        
    } catch (error) {
        console.error("\n==============================================");
        console.error(`\x1b[31m[JS FATAL ERROR]\x1b[0m Gagal inisialisasi/meminta Pairing Code.`);
        console.error(`\x1b[31mKEMUNGKINAN PENYEBAB:\x1b[0m`);
        console.error(`1. Dependensi belum diinstal (npm install).`);
        console.error(`2. Koneksi internet/VPN bermasalah.`);
        console.error(`3. Nomor target diblokir sementara oleh WhatsApp.`);
        console.error("==============================================\n");
        // console.error(error); // Buka komentar ini jika Anda perlu error detail dari Node.js
    }

    // Keluar setelah selesai (memberi waktu 10 detik untuk koneksi)
    setTimeout(() => {
        process.exit(0); 
    }, 10000); 

}

startBot();
