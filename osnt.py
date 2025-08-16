#!/usr/bin/env python3
import os
import requests
import json
import sys
import time

# Pastikan Anda sudah menginstal library ini: pip3 install requests
# Untuk menjalankan, gunakan perintah: python3 nama_file_anda.py

def clear_screen():
    """Fungsi untuk membersihkan layar terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def main_menu():
    """Menampilkan menu utama dan menerima input dari pengguna."""
    clear_screen()
    print("===============================")
    print("Selamat datang di Osint Sosmed")
    print("       by InsecX7")
    print("===============================")
    print("\nMenu:")
    print("1. Facebook OSINT")
    print("2. Instagram OSINT")
    print("3. Twitter OSINT")
    print("4. TikTok OSINT")
    print("5. Keluar")

    try:
        choice = int(input("\nKetik angka salah satu (misal: 2): "))
        return choice
    except ValueError:
        print("\nInput tidak valid. Masukkan angka.")
        input("Tekan Enter untuk kembali ke menu...")
        return 0

def facebook_osint():
    """Fungsi placeholder untuk tool Facebook OSINT."""
    clear_screen()
    print("======================")
    print("  Facebook OSINT")
    print("======================")
    print("\n[INFO] Untuk OSINT Facebook, diperlukan akses API resmi atau library pihak ketiga.")
    print("Contoh fitur yang bisa dikembangkan:")
    print(" - Mengumpulkan informasi profil publik (tanpa login)")
    print(" - Menganalisis grup publik yang diikuti")
    print(" - Mencari daftar teman (jika diatur publik)")
    print("\nFitur ini tidak diimplementasikan di sini karena keterbatasan API.")
    input("\nTekan Enter untuk kembali ke menu...")

def instagram_osint():
    """Fungsi untuk tool Instagram OSINT dengan fitur lengkap."""
    clear_screen()
    print("======================")
    print("  Instagram OSINT")
    print("======================")
    target_username = input("Masukkan username Instagram target: ")
    print(f"\n[INFO] Mencari informasi publik untuk: {target_username}")

    try:
        # URL untuk mendapatkan data profil dalam format JSON
        url = f"https://www.instagram.com/{target_username}/?__a=1&__d=1"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'X-Requested-With': 'XMLHttpRequest'
        }
        
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            user_info = data.get('graphql', {}).get('user', {})
            
            if not user_info:
                print("Username tidak ditemukan atau data tidak dapat diakses.")
                return
            
            # --- Menampilkan Informasi Profil ---
            print("\n====================")
            print("  Informasi Profil")
            print("====================")
            print(f"Nama Lengkap: {user_info.get('full_name', 'N/A')}")
            print(f"Username: {user_info.get('username', 'N/A')}")
            print(f"Jumlah Pengikut: {user_info.get('edge_followed_by', {}).get('count', 'N/A')}")
            print(f"Jumlah Mengikuti: {user_info.get('edge_follow', {}).get('count', 'N/A')}")
            print(f"Bio: {user_info.get('biography', 'N/A')}")
            print(f"URL: {user_info.get('external_url', 'N/A')}")
            print(f"Apakah Akun Privat?: {'Ya' if user_info.get('is_private') else 'Tidak'}")
            print(f"Apakah Akun Bisnis?: {'Ya' if user_info.get('is_business_account') else 'Tidak'}")
            
            # --- Menampilkan Postingan Terbaru (Contoh) ---
            print("\n=====================")
            print("  Postingan Terbaru")
            print("=====================")
            posts = user_info.get('edge_owner_to_timeline_media', {}).get('edges', [])
            if posts:
                for i, post in enumerate(posts[:3]): # Ambil 3 postingan terbaru
                    node = post.get('node', {})
                    shortcode = node.get('shortcode')
                    caption = node.get('edge_media_to_caption', {}).get('edges', [])
                    caption_text = caption[0].get('node', {}).get('text') if caption else 'Tidak ada deskripsi'
                    media_url = f"https://www.instagram.com/p/{shortcode}/"
                    
                    print(f"Postingan ke-{i+1}:")
                    print(f" - URL: {media_url}")
                    print(f" - Deskripsi: {caption_text[:50]}...")
                    print(f" - Jumlah Likes: {node.get('edge_liked_by', {}).get('count', 'N/A')}")
                    print(f" - Jumlah Komentar: {node.get('edge_media_to_comment', {}).get('count', 'N/A')}")
                    print("-" * 20)
            else:
                print("Tidak ada postingan yang ditemukan.")
                
        else:
            print(f"Gagal mengakses profil. Status code: {response.status_code}.")
            print("Pastikan username benar dan akun tidak privat.")
            
    except requests.exceptions.RequestException as e:
        print(f"Terjadi kesalahan koneksi: {e}")
    except json.JSONDecodeError:
        print("Gagal memproses data. Respon tidak dalam format JSON.")
    except Exception as e:
        print(f"Terjadi kesalahan yang tidak terduga: {e}")

    input("\nTekan Enter untuk kembali ke menu utama...")

def twitter_osint():
    """Fungsi placeholder untuk tool Twitter OSINT."""
    clear_screen()
    print("======================")
    print("   Twitter OSINT")
    print("======================")
    print("\n[INFO] Twitter (X) memiliki API yang sangat ketat dan sekarang berbayar.")
    print("Contoh fitur yang bisa dikembangkan:")
    print(" - Analisis pengikut dan cuitan")
    print(" - Analisis sentimen dari cuitan")
    print(" - Mengekstrak cuitan dari waktu ke waktu")
    print("\nFitur ini tidak diimplementasikan karena keterbatasan API.")
    input("\nTekan Enter untuk kembali ke menu...")

def tiktok_osint():
    """Fungsi placeholder untuk tool TikTok OSINT."""
    clear_screen()
    print("======================")
    print("   TikTok OSINT")
    print("======================")
    print("\n[INFO] TikTok tidak memiliki API publik yang mudah diakses.")
    print("Contoh fitur yang bisa dikembangkan:")
    print(" - Mengekstrak metadata video")
    print(" - Mengidentifikasi lokasi dari video")
    print(" - Menganalisis pola interaksi")
    print("\nFitur ini tidak diimplementasikan karena memerlukan web scraping yang kompleks.")
    input("\nTekan Enter untuk kembali ke menu...")

if __name__ == "__main__":
    try:
        while True:
            pilihan = main_menu()
            if pilihan == 1:
                facebook_osint()
            elif pilihan == 2:
                instagram_osint()
            elif pilihan == 3:
                twitter_osint()
            elif pilihan == 4:
                tiktok_osint()
            elif pilihan == 5:
                print("\nTerima kasih telah menggunakan InsecX7 OSINT Tools!")
                sys.exit(0)
            else:
                continue
    except KeyboardInterrupt:
        print("\nProgram dihentikan oleh pengguna.")
        sys.exit(0)
