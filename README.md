# Allzip

<p align="center"><img src="assets/logo.png" width="160" alt="Allzip logo"></p>

<p align="center">
  <b>เครื่องมือบีบอัดไฟล์และโฟลเดอร์เป็น ZIP ความเร็วสูงในคลิกเดียวสำหรับ Linux (GNOME Nautilus) และ Windows</b><br>
  <i>Ultra-fast 1-click ZIP compressor for files and folders on Linux GNOME Nautilus and Windows.</i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT">
  <img src="https://img.shields.io/badge/Python-3.8+-yellow.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/Platform-Linux%20%7C%20Windows-orange.svg" alt="Platform: Linux and Windows">
  <a href="https://github.com/n0ngXarm/Allzip/actions/workflows/tests.yml"><img src="https://github.com/n0ngXarm/Allzip/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
  <a href="https://ko-fi.com/n0ngXarm"><img src="https://img.shields.io/badge/Ko--fi-F16061?style=flat&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>
  <a href="https://buymeacoffee.com/n0ngXarm"><img src="https://img.shields.io/badge/Buy_Me_A_Coffee-FFDD00?style=flat&logo=buy-me-a-coffee&logoColor=black" alt="Buy Me A Coffee"></a>
</p>

<p align="center">
  <a href="https://github.com/n0ngXarm/Allzip/releases/download/v1.1.2/Allzip-1.1.2-windows-x64-setup.exe"><img src="https://img.shields.io/badge/Download-Windows%201.1.2%20Setup.exe-107973?style=for-the-badge" alt="Download Windows Setup.exe"></a>
  <a href="https://github.com/n0ngXarm/Allzip/releases/latest"><img src="https://img.shields.io/badge/Releases-Latest%20v1.1.2-205b97?style=for-the-badge" alt="Latest Release"></a>
</p>

<p align="center"><b>ใช้ฟรี 100% ออฟไลน์</b> · Windows มี Setup.exe พร้อม runtime · Linux ติดตั้งผ่าน <code>./install.sh</code></p>

---

[ภาษาไทย](#ภาษาไทย) | [English](#english)

---

<a name="ภาษาไทย"></a>
## ภาษาไทย

**Allzip** เป็นเครื่องมือสำหรับบีบอัดไฟล์และโฟลเดอร์เป็นไฟล์ `.zip` อย่างรวดเร็ว ออกแบบมาให้ทำงานร่วมกับระบบปฏิบัติการ Linux ได้อย่างราบรื่น ไม่ว่าจะเป็นการคลิกขวาในตัวจัดการไฟล์ (Nautilus), การเปิดผ่านเมนูแอปพลิเคชัน, หรือการใช้งานผ่าน Command Line

### คุณสมบัติเด่น
* **1-Click Compression**: คลิกขวาที่ไฟล์หรือโฟลเดอร์ใน Nautilus แล้วสั่งบีบอัดได้ทันที
* **Multi-core Turbo Speed**: บน Linux เลือก **7-Zip (`7z`)** หรือ `zip` หากมี ส่วน Windows ใช้ Python `zipfile` ที่มากับโปรแกรม ยังไม่มีผลทดสอบโฟลเดอร์ขนาด 10+ GB
* **ป้องกันบีบไฟล์ซ้ำอัตโนมัติ**: เมื่อเลือกหลายไฟล์พร้อมกัน ระบบจะข้ามไฟล์ที่เป็น `.zip` อยู่แล้วให้อัตโนมัติ ป้องกันการเกิดไฟล์ `.zip.zip`
* **แจ้งไฟล์ที่อ่านไม่ได้**: ถ้าอ่านไฟล์ไม่ได้จะรายงานความล้มเหลว ไม่แสดง ZIP ที่ข้อมูลไม่ครบเป็นผลสำเร็จ
* **ป้องกันไฟล์ซ้ำอัจฉริยะ**: หากมีไฟล์ ZIP ชื่อเดิมอยู่แล้ว ระบบจะแสดงหน้าต่างถามว่าต้องการ *"เขียนทับ"*, *"สร้างชื่อใหม่ (เช่น Folder (1).zip)"* หรือ *"ยกเลิก"*
* **แสดง Progress Bar พร้อมปุ่มยกเลิก**: เมื่อบีบอัดโฟลเดอร์ขนาดใหญ่ (>25 MB หรือ >50 ไฟล์) จะมีหน้าต่างแจ้งเตือนและสามารถกดยกเลิกกลางคันได้ตลอดเวลา
* **ทดสอบชื่อไฟล์ภาษาไทย**: ปลอดภัยกับชื่อโฟลเดอร์และไฟล์ภาษาไทย รวมถึงอักขระพิเศษ
* **แจ้งเตือน Desktop Notification**: เมื่อบีบอัดสำเร็จ จะมี Notification บอกขนาดไฟล์และตำแหน่งที่บันทึก

---

### วิธีติดตั้ง (Quick Install)

เปิด Terminal แล้วคัดลอกคำสั่งไปวาง:

```bash
git clone https://github.com/n0ngXarm/Allzip.git
cd Allzip
./install.sh
```

---

### วิธีใช้งาน

1. **ผ่านเมนูคลิกขวา (Nautilus):**
   * เลือกไฟล์หรือโฟลเดอร์ $\rightarrow$ คลิกขวา $\rightarrow$ **Scripts** $\rightarrow$ **Allzip**
2. **ผ่าน Application Launcher:**
   * เปิดเมนูแอปพลิเคชันในเครื่อง ค้นหา **"Allzip"** แล้วคลิกเปิดเพื่อเลือกไฟล์
3. **ผ่าน Terminal (CLI):**
   ```bash
   zip-folder /path/to/my-folder
   ```

---

<a name="english"></a>
## English

**Allzip** is a lightweight, high-performance 1-click ZIP compressor designed for Linux GNOME Nautilus desktop environments.

### Features
* **1-Click Context Menu**: Right-click any file or folder in Nautilus to compress immediately.
* **Multi-core Turbo Speed**: On Linux, uses available **7-Zip (`7z`)** or `zip`, falling back to Python. Windows uses bundled Python zipfile in a background worker. Archives over 10 GB have not been acceptance-tested.
* **Smart Duplicate Archive Prevention**: Automatically skips existing `.zip` archives when multiple files are selected, preventing redundant `.zip.zip` archives.
* **Permission & Error Resilient**: Reports unreadable files as failures and preserves a previous archive when compression fails.
* **Smart Collision Handling**: Prompts with Overwrite / New Name / Cancel if the target ZIP already exists.
* **Cancellable Progress Indicator**: Linux/Zenity offers a progress dialog for larger inputs; cancellation is checked between files/folders. Windows shows status and waits for compression before closing.
* **Unicode & UTF-8 Safe**: Regression tests cover Thai filenames and empty folders; filesystem and path limits still apply.
* **Desktop Notifications**: Instant notification upon completion displaying final archive size and path.

### Installation
```bash
git clone https://github.com/n0ngXarm/Allzip.git
cd Allzip
./install.sh
```

---

## ชุดโปรแกรมออฟไลน์ฟรีจาก n0ngXarm (Desktop Suite)

| โปรแกรม | ความสามารถหลัก | แพลตฟอร์ม |
| --- | --- | --- |
| **[FILE-to-file](https://github.com/n0ngXarm/FILE-to-file)** | แปลงไฟล์รูปภาพ, PDF, เอกสาร Office, วิดีโอ, เสียง และ GIF ออฟไลน์ 100% | Linux · Windows |
| **[GETEdit](https://github.com/n0ngXarm/GETEdit)** | จัดหน้า PDF, แก้ไข/พิมพ์ข้อความทับ และรวมเอกสารหลายรูปแบบ | Linux · Windows |
| **[Allzip](https://github.com/n0ngXarm/Allzip)** | บีบอัดไฟล์และโฟลเดอร์เป็น ZIP เต็มสปีดทุกคอร์ใน 1 คลิก | Linux · Windows |
| **[Send-to-device](https://github.com/n0ngXarm/Send-to-device)** | ส่งไฟล์และโฟลเดอร์ระหว่างอุปกรณ์ของคุณผ่าน Tailscale Taildrop | Linux · Windows · macOS |

---

## สนับสนุนผู้พัฒนา / Support & Donation
โปรเจกต์นี้เปิดให้ทุกคนใช้งานได้ **ฟรี 100% (Open Source)** ภายใต้สัญญาอนุญาต MIT  
หากเครื่องมือนี้ช่วยให้คุณบีบอัดไฟล์ได้สะดวกรวดเร็วขึ้น สามารถร่วมสนับสนุนผู้พัฒนาได้ครับ:

<details>
<summary><b>สแกนผ่าน PromptPay QR (คลิกเพื่อดู QR Code)</b></summary>
<br>
<p><i>สแกนผ่านแอปธนาคารไทยได้ทุกธนาคาร (เงินเข้าบัญชีผู้พัฒนาโดยตรง 0% ค่าธรรมเนียม):</i></p>
<p align="left">
  <img src="assets/promptpay.jpeg" alt="PromptPay QR Code" width="220">
</p>
</details>

<br>

<details>
<summary><b>ช่องทางสนับสนุนสากล (Ko-fi / Buy Me a Coffee)</b></summary>
<br>
<p align="left">
  <a href="https://ko-fi.com/n0ngXarm">
    <img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="ko-fi" height="34">
  </a>
  &nbsp;&nbsp;
  <a href="https://buymeacoffee.com/n0ngXarm">
    <img src="https://img.buymeacoffee.com/button-api/?text=Buy me a coffee&slug=n0ngXarm&button_colour=FFDD00&font_colour=000000&font_family=Cookie&outline_colour=000000&coffee_colour=ffffff" height="34" alt="Buy Me A Coffee" />
  </a>
</p>
<ul>
  <li><b>Ko-fi:</b> <a href="https://ko-fi.com/n0ngXarm">ko-fi.com/n0ngXarm</a></li>
  <li><b>Buy Me a Coffee:</b> <a href="https://buymeacoffee.com/n0ngXarm">buymeacoffee.com/n0ngXarm</a></li>
  <li><b>GitHub Sponsor:</b> กดปุ่ม <b>Sponsor</b> ที่ด้านบนของ Repository ได้เลยครับ</li>
</ul>
</details>

---

## License
This project is licensed under the [MIT License](LICENSE).

## Windows 10/11 x64

[ดาวน์โหลด Allzip 1.1.2 Setup.exe](https://github.com/n0ngXarm/Allzip/releases/download/v1.1.2/Allzip-1.1.2-windows-x64-setup.exe) · [ผลและไฟล์ตรวจสอบ](https://github.com/n0ngXarm/Allzip/releases/tag/v1.1.2)

เปิด Setup.exe แล้วทำตามขั้นตอน ติดตั้งเฉพาะบัญชีผู้ใช้ มีทางลัด Start Menu และถอนติดตั้งผ่าน Settings → Apps ได้ ไม่ต้องลง Python หรือ Node.js เอง

ตัวติดตั้งผ่าน Windows CI: ติดตั้ง เปิดโปรแกรมจากพาธภาษาไทยและช่องว่าง ติดตั้งซ้ำ ตรวจทางลัดและรายการถอนติดตั้ง แล้วถอนติดตั้งโดยคงไฟล์ตัวอย่างของผู้ใช้ไว้ อ่านรายละเอียดและข้อจำกัดใน [docs/WINDOWS_INSTALLER.md](docs/WINDOWS_INSTALLER.md) การทดสอบนี้ไม่ใช่การยืนยันบนเครื่อง Windows 10/11 ของผู้ใช้จริง

ไฟล์ยัง **ไม่มีลายเซ็นดิจิทัล** จึงอาจมี SmartScreen เตือน มี checksum และรายงานการสแกนในหน้า release โปรแกรมไม่เพิ่ม firewall exceptions, antivirus exclusions, services หรือ startup tasks

Windows มีหน้าต่างเลือกไฟล์/โฟลเดอร์ สร้าง ZIP ข้างต้นฉบับ และตั้งชื่อใหม่เมื่อชื่อซ้ำ งานบีบอัดทำใน background; ให้รอเสร็จก่อนปิด โปรแกรมตรวจ ZIP ก่อนเผยแพร่และเก็บ ZIP เก่าไว้หากสร้างไฟล์ใหม่ล้มเหลว

## Agent instructions

Read [AGENTS.md](AGENTS.md), PROJECT_PROGRESS.md and the project skill under `.agents/skills/` before maintenance. These are repository-local instructions; no global installation is needed.
