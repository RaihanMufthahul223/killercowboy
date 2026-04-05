# Roadmap Pengembangan Game Action Platformer

Dokumen ini merangkum *roadmap* pengembangan game *action platformer* pada tingkat *high-level*. Tujuannya adalah sebagai panduan dan pencatatan *issue tracker* agar pengembangan memiliki visi prioritas yang jelas pada setiap fase rilis tanpa terjebak dalam masalah kode detail pada awalnya.

## Phase 1: Engine Foundation & Core Physics (Greyboxing)
Fokus pada pembangunan prototipe pergerakan pemain dan dunia menggunakan *placeholder* visual (bentuk kotak simpel).
- **Game Engine Loop**: Penyesuaian waktu pembaruan logika (*delta time*) agar kecepatan *game* konsisten di berbagai perangkat keras.
- **Player Controller**: Fondasi status logika pemain (*Finite State Machine*) untuk berjalan, jatuh, dan melompat.
- **Collision Setup**: Mengelola pendeteksi tabrakan karakter terhadap dinding atau lantai (*Solid Obstacles*) secara kokoh agar entitas fisik tidak saling tembus.

## Phase 2: Core Combat & Shooting Mechanic
Mengimplementasikan pondasi fungsional mekanik senjata *revolver* atau penembak di 8 arah mata angin.
- **Directional Input**: Implementasi deteksi arah bidikan (atas, bawah, kiri, kanan, dan setiap diagonal).
- **Projectile System**: Siklus kemunculan proyektil dengan pergerakan vektor kecepatan, serta pemusnahan objek jika menghantam layar batas mati.
- **Hit Registration**: Interaksi antara tembakan proyektil dan target tes/musuh (*dummy*) hingga deteksi tembok halangan.
- **Weapon Logic**: Mengelola sistem rekam cadang dan hitung mundur tembakan (*Reload* dan *Ammo constraint*).

## Phase 3: Visual Translation & Animation
Mentransisi *game* dari *prototype* dasar menjadi fase visual dengan integrasi aset grafis permanen yang telah ada.
- **Sprite Animation System**: Rendering dan pembaharuan *spritesheet* visual tokoh karakter yang secara lincah merespons dengan kondisi logika pemain di Phase 1 (lari, tembak, lompat).
- **Visual Projectiles**: Integrasi aset nyata tembakan atau partikel senapan.
- **Static Tileset**: Mendesain aset untuk bata pijakan atau tampilan tanah sesuai tema visual permainan.

## Phase 4: Camera Dynamic & Level Architecture
Membangun ruang area bermain (*level design*) yang luas dan mulus seakan-akan merupakan petualah tanpa batas.
- **Persistent Camera Viewport**: Menghubungkan titik kamera pada posisi pelacakan sang pemain pusat secara dinamis.
- **Map System Integration**: Penghubung aliran level dari aplikasi editor grafis pihak ketiga demi menunjang tata kelola dunia *game*.
- **Map Transitioning**: Membangun perpindahan modul antar ruang/level layaknya game bergenre peta terbuka atau metroidvania.

## Phase 5: Enemy Ecosystem & AI Development
Membedakan parameter musuh yang dinamis agar mampu berinteraksi pada kondisi lingkungan secara fungsional.
- **Enemy Asset Integration**: Menyusun *sprites* untuk identitas *cyborgs/mecha*.
- **Artificial Intelligence System**: Memberi program pola pikir kepada musuh untuk sekedar menjaga wilayah atau melakukan pengejaran hingga batas area serang yang ditentukan.
- **HP & Damage Pipeline**: Penentuan parameter keseimbangan nyawa antara sang musuh dan sang karakter utama yang berdampak pada *Hitbox* sentuhan luka.

## Phase 6: Game Feel, Juice & Atmosphere Polish
Meningkatkan nuansa respon permainan melalui *sound* pengiring dan kepuasan indra visual (*Psychedelic Space Western*).
- **Audio Feedback**: Pembuatan perpustakaan efek suara pada hentakan dasar atau lontaran mesin mekanik (*Spatial SFX*).
- **Soundtrack Integration**: Tata letak suara latar belakang (*Background Music*).
- **Screen & Core Feedback**: Efek kejut layar pada getaran tembakan hingga efek khusus pertikular pada tubrukan (asap & api).
- **HUD Design**: Modul Informasi sisa nyawa, ketersediaan amunisi dan integrasi *UI visual*.
